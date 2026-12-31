/* CivicSense Access — Centralized Frontend API Client
 * Supports timeout, normalized errors, automatic refresh-token retry, and strict auth.
 * Never fabricates success responses on backend failure.
 */
(function (global) {
  const BASE = (global.CIVICSENSE_API_BASE || "").replace(/\/$/, "");
  const DEFAULT_TIMEOUT_MS = 15000;

  let _accessToken = null;
  let _refreshPromise = null;
  let _onAuthExpired = null;

  function setAccessToken(tok) { _accessToken = tok || null; }
  function getAccessToken() { return _accessToken; }
  function onAuthExpired(fn) { _onAuthExpired = fn; }

  async function rawFetch(path, opts = {}) {
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), opts.timeoutMs || DEFAULT_TIMEOUT_MS);
    const headers = { "Content-Type": "application/json", ...(opts.headers || {}) };
    if (_accessToken && !headers.Authorization) {
      headers.Authorization = `Bearer ${_accessToken}`;
    }
    try {
      const res = await fetch(BASE + path, {
        credentials: "same-origin",
        ...opts,
        headers,
        signal: ctrl.signal,
      });
      const contentType = res.headers.get("content-type") || "";
      const data = contentType.includes("application/json")
        ? await res.json().catch(() => ({}))
        : await res.text().catch(() => "");
      return { res, data };
    } catch (err) {
      if (err && err.name === "AbortError") {
        throw new Error("Request timed out. Please check your connection and try again.");
      }
      throw new Error(err && err.message ? err.message : "Network error. Unable to reach server.");
    } finally {
      clearTimeout(timer);
    }
  }

  async function tryRefresh() {
    if (_refreshPromise) return _refreshPromise;
    _refreshPromise = (async () => {
      try {
        const { res, data } = await rawFetch("/api/v1/auth/refresh", { method: "POST", body: "{}" });
        if (!res.ok) return false;
        if (data && data.session && data.session.access_token) {
          _accessToken = data.session.access_token;
        }
        return true;
      } catch (_) {
        return false;
      } finally {
        _refreshPromise = null;
      }
    })();
    return _refreshPromise;
  }

  async function request(path, opts = {}, _retried = false) {
    const { res, data } = await rawFetch(path, opts);
    const isAuthRoute = path.startsWith("/api/v1/auth/");
    if (res.status === 401 && !isAuthRoute && !_retried && _accessToken) {
      const ok = await tryRefresh();
      if (ok) return request(path, opts, true);
      _accessToken = null;
      if (typeof _onAuthExpired === "function") _onAuthExpired();
    }
    if (!res.ok) {
      const detail =
        data && typeof data === "object" && data.detail
          ? typeof data.detail === "string"
            ? data.detail
            : JSON.stringify(data.detail)
          : `Request failed (HTTP ${res.status})`;
      const e = new Error(detail);
      e.status = res.status;
      e.data = data;
      throw e;
    }
    return data;
  }

  const get = (p, o) => request(p, { method: "GET", ...o });
  const post = (p, b, o) => request(p, { method: "POST", body: JSON.stringify(b ?? {}), ...o });
  const put = (p, b, o) => request(p, { method: "PUT", body: JSON.stringify(b ?? {}), ...o });
  const patch = (p, b, o) => request(p, { method: "PATCH", body: JSON.stringify(b ?? {}), ...o });
  const del = (p, o) => request(p, { method: "DELETE", ...o });

  global.CivicAPI = {
    setAccessToken,
    getAccessToken,
    onAuthExpired,
    healthz: () => get("/healthz"),
    status: () => get("/api/v1/status"),
    dbHealth: () => get("/api/v1/health/db"),
    androidRelease: () => get("/api/v1/release/android"),

    // Auth
    register: (payload) => post("/api/v1/auth/register", payload),
    login: (payload) => post("/api/v1/auth/login", payload),
    refresh: (tok) => post("/api/v1/auth/refresh", tok ? { refresh_token: tok } : {}),
    logout: () => post("/api/v1/auth/logout", {}),
    me: () => get("/api/v1/auth/me"),
    resendVerification: (email) => post("/api/v1/auth/email/resend", { email }),
    verifyEmail: (token) => post("/api/v1/auth/email/verify", { token }),
    requestPasswordReset: (email) => post("/api/v1/auth/password-reset/request", { email }),
    confirmPasswordReset: (token, new_password) => post("/api/v1/auth/password-reset/confirm", { token, new_password }),
    deleteAccount: () => del("/api/v1/auth/account?confirm=true"),

    // Dashboard & Preferences / Accessibility / Experiences
    dashboardSummary: () => get("/api/v1/dashboard/summary"),
    getPreferences: () => get("/api/v1/preferences"),
    savePreferences: (p) => put("/api/v1/preferences", p),
    getExperiences: () => get("/api/v1/experiences"),

    // Journeys (Need2Path)
    listJourneys: (status) => get(`/api/v1/journeys${status ? `?status=${encodeURIComponent(status)}` : ""}`),
    createJourney: (b) => post("/api/v1/journeys", b),
    saveJourneyStep: (id, b) => post(`/api/v1/journeys/${encodeURIComponent(id)}/steps`, b),
    pauseJourney: (id) => post(`/api/v1/journeys/${encodeURIComponent(id)}/pause`, {}),
    resumeJourney: (id) => post(`/api/v1/journeys/${encodeURIComponent(id)}/resume`, {}),
    completeJourney: (id) => post(`/api/v1/journeys/${encodeURIComponent(id)}/complete`, {}),
    cancelJourney: (id) => post(`/api/v1/journeys/${encodeURIComponent(id)}/cancel`, {}),
    deleteJourney: (id) => del(`/api/v1/journeys/${encodeURIComponent(id)}`),

    // Documents (DocSense)
    listDocuments: (q = "", cat = "") => get(`/api/v1/documents?q=${encodeURIComponent(q)}&category=${encodeURIComponent(cat)}`),
    createDocument: (b) => post("/api/v1/documents", b),
    updateDocument: (id, b) => patch(`/api/v1/documents/${encodeURIComponent(id)}`, b),
    deleteDocument: (id) => del(`/api/v1/documents/${encodeURIComponent(id)}`),

    // Reminders & Notifications (CivicPulse)
    listReminders: (status) => get(`/api/v1/reminders${status ? `?status=${encodeURIComponent(status)}` : ""}`),
    createReminder: (b) => post("/api/v1/reminders", b),
    updateReminder: (id, b) => patch(`/api/v1/reminders/${encodeURIComponent(id)}`, b),
    completeReminder: (id) => post(`/api/v1/reminders/${encodeURIComponent(id)}/complete`, {}),
    deleteReminder: (id) => del(`/api/v1/reminders/${encodeURIComponent(id)}`),

    listNotifications: (includeArchived = false) => get(`/api/v1/notifications?include_archived=${includeArchived ? "true" : "false"}`),
    createNotification: (b) => post("/api/v1/notifications", b),
    markNotificationRead: (id) => patch(`/api/v1/notifications/${encodeURIComponent(id)}/read`, {}),
    archiveNotification: (id) => patch(`/api/v1/notifications/${encodeURIComponent(id)}/archive`, {}),
    markAllNotificationsRead: () => post("/api/v1/notifications/read-all", {}),
    deleteNotification: (id) => del(`/api/v1/notifications/${encodeURIComponent(id)}`),

    // Communication / AI (BhashaBridge)
    listSessions: () => get("/api/v1/communication/sessions"),
    listMessages: (sid) => get(`/api/v1/communication/sessions/${encodeURIComponent(sid)}/messages`),
    sendMessage: (b) => post("/api/v1/communication/send", b),
    deleteSession: (sid) => del(`/api/v1/communication/sessions/${encodeURIComponent(sid)}`),

    // EvidenceLock
    searchEvidence: (q = "") => get(`/api/v1/evidence/search?q=${encodeURIComponent(q)}`),
    reportEvidence: (source_id, issue_note) => post("/api/v1/evidence/report", { source_id, issue_note }),

    // Government / Health / Everyday / AAC / Devices
    govServices: () => get("/api/v1/government/services"),
    listHealth: (c) => get(`/api/v1/health/${c}`),
    addHealth: (c, data) => post(`/api/v1/health/${c}`, { data }),
    deleteHealth: (c, id) => del(`/api/v1/health/${c}/${encodeURIComponent(id)}`),
    allergyPreflight: (ingredients_text, declared_allergens) => post("/api/v1/health/allergy-preflight", { ingredients_text, declared_allergens }),
    listEveryday: (c) => get(`/api/v1/everyday/${c}`),
    addEveryday: (c, data) => post(`/api/v1/everyday/${c}`, { data }),
    deleteEveryday: (c, id) => del(`/api/v1/everyday/${c}/${encodeURIComponent(id)}`),
    aacPhrases: () => get("/api/v1/aac/phrases"),
    listDevices: () => get("/api/v1/devices"),

    // Profile, Consent, Privacy
    getProfile: () => get("/api/v1/profile"),
    saveProfile: (b) => put("/api/v1/profile", b),
    listConsent: () => get("/api/v1/consent"),
    setConsent: (scope, granted) => post("/api/v1/consent", { data: { scope, granted } }),
    exportData: () => get("/api/v1/privacy/export"),
    deleteAllData: () => del("/api/v1/privacy/data?confirm=true"),
  };
})(window);
