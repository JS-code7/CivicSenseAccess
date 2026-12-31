/* CivicSense Access — Accessible Multi-Engine Web Application
 * Connects strictly to FastAPI endpoints via window.CivicAPI.
 * Zero fake dashboard metrics, zero fabricated provider claims.
 */
(() => {
  const ICONS = {
    home: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 10v10h14V10"/></svg>`,
    ask: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>`,
    gov: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M5 21V7l7-4 7 4v14"/><path d="M9 11v6M15 11v6"/></svg>`,
    health: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/></svg>`,
    docs: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="8" y1="13" x2="16" y2="13"/><line x1="8" y1="17" x2="14" y2="17"/></svg>`,
    everyday: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="3"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>`,
    aac: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>`,
    alerts: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>`,
    myspace: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 20c0-4 3.6-7 8-7s8 3 8 7"/></svg>`,
    access: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5" r="2"/><path d="M5 9h14M12 9v5l-3 7M12 14l3 7"/></svg>`,
    shield: `<svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>`,
  };

  const I18N = {
    en: {
      home: "Home Dashboard", ask: "AI Assistant", gov: "Government Services",
      health: "Health & Wellness", docs: "Documents", everyday: "Everyday Life",
      aac: "AAC Communication", alerts: "Notifications", myspace: "My Space & App",
      access: "Accessibility", sources: "Evidence Sources",
      welcome: "Welcome to CivicSense Access",
      tagline: "Technology should adapt to people — not make people adapt to technology.",
      groupCore: "Core Experience", groupServices: "Services & Care", groupTools: "Access & Account",
    },
    hi: {
      home: "होम डैशबोर्ड", ask: "AI सहायक", gov: "सरकारी सेवाएँ",
      health: "स्वास्थ्य और देखभाल", docs: "दस्तावेज़", everyday: "दैनिक जीवन",
      aac: "AAC संवाद", alerts: "सूचनाएँ और रिमाइंडर", myspace: "मेरा स्थान व ऐप",
      access: "सुलभता सेटिंग्स", sources: "सत्यापित स्रोत",
      welcome: "CivicSense Access में आपका स्वागत है",
      tagline: "तकनीक को लोगों के अनुसार ढलना चाहिए — लोगों को तकनीक के अनुसार नहीं।",
      groupCore: "मुख्य अनुभव", groupServices: "सेवाएँ और देखभाल", groupTools: "सुलभता और खाता",
    },
    gu: {
      home: "હોમ ડેશબોર્ડ", ask: "AI સહાયક", gov: "સરकारी સેવાઓ",
      health: "આરોગ્ય અને સંભાળ", docs: "દસ્તાવેજો", everyday: "દૈનિક જીવન",
      aac: "AAC સંવાદ", alerts: "સૂચનાઓ અને રિમાઇન્ડર", myspace: "મારી જગ્યા અને એપ",
      access: "સુલભતા સેટિંગ્સ", sources: "ચકાસાયેલ સ્રોત",
      welcome: "CivicSense Access માં આપનું સ્વાગત છે",
      tagline: "ટેક્નોલોજીએ લોકોને અનુરૂપ બનવું જોઈએ — લોકોએ ટેક્નોલોજીને નહીં.",
      groupCore: "મુખ્ય અનુભવ", groupServices: "સેવાઓ અને સંભાળ", groupTools: "સુલભતા અને ખાતું",
    },
  };

  const THEME_META = [
    { id: "kids_play", name: "Kids Play & Discover", desc: "Friendly, colourful, encouraging and easy to explore with large controls.", swatches: ["#0369A1", "#FFCF43", "#12A99A", "#E0F2FE"] },
    { id: "everyday_life", name: "Everyday Life", desc: "Clean, organized, modern workspace built for daily citizen productivity.", swatches: ["#18345B", "#2B8FD7", "#12A99A", "#F3F6FA"] },
    { id: "wonderland", name: "Wonderland Experience", desc: "Calm, nature-inspired, reassuring layout with generous breathing room.", swatches: ["#275E55", "#6D5B97", "#7DB3A4", "#FBF8F1"] },
  ];

  const NAV_ITEMS = [
    { id: "home", icon: "home", group: "groupCore" },
    { id: "ask", icon: "ask", group: "groupCore" },
    { id: "alerts", icon: "alerts", group: "groupCore", badge: true },
    { id: "gov", icon: "gov", group: "groupServices" },
    { id: "health", icon: "health", group: "groupServices" },
    { id: "docs", icon: "docs", group: "groupServices" },
    { id: "everyday", icon: "everyday", group: "groupServices" },
    { id: "aac", icon: "aac", group: "groupTools" },
    { id: "sources", icon: "shield", group: "groupTools" },
    { id: "access", icon: "access", group: "groupTools" },
    { id: "myspace", icon: "myspace", group: "groupTools" },
  ];

  const state = {
    authMode: "login",
    user: null,
    isGuest: false,
    route: "home",
    status: null,
    dbHealth: null,
    androidRelease: null,
    prefs: {
      experience_theme: "everyday_life", language: "en", appearance: "light",
      surface_mode: "adaptive_glass", font_scale: 1.0, reduced_motion: false,
      reduced_transparency: false, simple_language: false, card_density: "comfortable",
      quiet_hours_start: "", quiet_hours_end: "", notifications_enabled: true,
      haptics_enabled: false, store_conversations: true,
    },
    profile: {},
    summary: null,
    journeys: [], journeyFilter: "",
    govServices: [], govSearch: "",
    documents: [], docSearch: "", docCat: "", docReadiness: null, docMeta: {},
    reminders: [], notifications: [], unread: 0, showArchived: false,
    sessions: [], activeSessionId: null, messages: [], lastAi: null, draftTranscript: "",
    sources: [], srcSearch: "",
    healthTab: "medications", healthItems: [], allergyResult: null,
    everydayTab: "bills", everydayItems: [],
    aacPhrases: [], aacCategory: "all",
    consents: [], devices: [],
    busy: false,
  };

  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  const t = (k) => (I18N[state.prefs.language] || I18N.en)[k] || I18N.en[k] || k;
  const API = window.CivicAPI;

  function toast(msg, kind = "") {
    const el = $("toast");
    el.textContent = msg;
    el.className = "toast" + (kind ? ` ${kind}` : "");
    el.style.display = "block";
    clearTimeout(window._csToast);
    window._csToast = setTimeout(() => { el.style.display = "none"; }, 3200);
  }

  function openModal(title, html, onMount) {
    $("modalTitle").textContent = title;
    $("modalBody").innerHTML = html;
    $("modalBackdrop").classList.add("open");
    if (typeof onMount === "function") onMount($("modalBody"));
    const first = $("modalBody").querySelector("button, input, select, textarea, a");
    if (first) first.focus();
  }
  function closeModal() { $("modalBackdrop").classList.remove("open"); }

  function applyThemeTokens() {
    const root = document.documentElement;
    root.setAttribute("data-theme", state.prefs.experience_theme || "everyday_life");
    let appMode = state.prefs.appearance || "light";
    if (appMode === "system") {
      appMode = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    }
    root.setAttribute("data-appearance", appMode);
    root.setAttribute("data-surface", state.prefs.surface_mode || "adaptive_glass");
    root.setAttribute("data-density", state.prefs.card_density || "comfortable");
    root.setAttribute("data-reduced-motion", String(Boolean(state.prefs.reduced_motion)));
    root.setAttribute("data-reduced-transparency", String(Boolean(state.prefs.reduced_transparency)));
    root.style.setProperty("--font-scale", String(state.prefs.font_scale || 1.0));
    root.lang = state.prefs.language || "en";
    if ($("quickLang")) $("quickLang").value = state.prefs.language || "en";
    if ($("quickTheme")) $("quickTheme").value = state.prefs.experience_theme || "everyday_life";
  }

  function showView(name) {
    $("splashView").style.display = name === "splash" ? "flex" : "none";
    $("authView").style.display = name === "auth" ? "flex" : "none";
    $("mainApp").classList.toggle("visible", name === "app");
    if (name !== "app") $("mainApp").style.display = "none";
    else $("mainApp").style.display = "";
  }

  function setSplash(pct, msg) {
    $("splashBar").style.width = pct + "%";
    $("splashTrack").setAttribute("aria-valuenow", String(Math.round(pct)));
    $("splashPct").textContent = Math.round(pct) + "%";
    $("splashStatus").textContent = msg;
  }

  function setAuthMsg(msg, kind = "") {
    const el = $("authMsg");
    el.textContent = msg;
    el.className = "notice" + (kind ? ` notice-${kind}` : "");
  }

  async function runStartup() {
    showView("splash");
    try {
      setSplash(20, "Checking API health…");
      await API.healthz();
      setSplash(45, "Checking runtime providers & database…");
      const [st, dbh, rel] = await Promise.all([API.status(), API.dbHealth(), API.androidRelease()]);
      state.status = st;
      state.dbHealth = dbh;
      state.androidRelease = rel;
      if ($("authEnvChip")) $("authEnvChip").textContent = `${dbh.dialect.toUpperCase()} • ${st.ai_status}`;
      setSplash(75, "Checking active session…");
      try {
        const me = await API.me();
        state.user = me.user;
        state.isGuest = false;
        setSplash(100, "Session restored.");
        await loadAllData();
        showView("app");
        render();
        return;
      } catch (_) {
        // Attempt silent cookie refresh
        try {
          const ref = await API.refresh();
          if (ref && ref.user) {
            state.user = ref.user;
            state.isGuest = false;
            if (ref.session && ref.session.access_token) API.setAccessToken(ref.session.access_token);
            await loadAllData();
            showView("app");
            render();
            return;
          }
        } catch (__) { /* unauthenticated — show Sign In */ }
      }
      setSplash(100, "Ready.");
      setTimeout(() => showView("auth"), 140);
    } catch (e) {
      setSplash(100, "Server connection issue: " + e.message);
      if ($("authEnvChip")) $("authEnvChip").textContent = "Backend unreachable";
    }
  }

  async function loadAllData() {
    try {
      const [prefs, sum, jrn, gov, docs, rem, ntf, ses, src, aac, dev, prof, cons, st, rel] = await Promise.all([
        API.getPreferences(), API.dashboardSummary(), API.listJourneys(), API.govServices(),
        API.listDocuments(state.docSearch, state.docCat), API.listReminders(),
        API.listNotifications(state.showArchived), API.listSessions(), API.searchEvidence(state.srcSearch),
        API.aacPhrases(), API.listDevices(), API.getProfile(), API.listConsent(),
        API.status(), API.androidRelease(),
      ]);
      state.prefs = { ...state.prefs, ...prefs };
      state.summary = sum;
      state.journeys = jrn.items || [];
      state.govServices = gov.services || [];
      state.documents = docs.items || [];
      state.docReadiness = docs.readiness || null;
      state.docMeta = { ocr_status: docs.ocr_status, ocr_provider: docs.ocr_provider, upload_storage_status: docs.upload_storage_status };
      state.reminders = rem.items || [];
      state.notifications = ntf.items || [];
      state.unread = ntf.unread_count || 0;
      state.sessions = ses.items || [];
      state.sources = src.items || [];
      state.aacPhrases = aac.phrases || [];
      state.devices = dev.devices || [];
      state.profile = prof.profile || {};
      state.consents = cons.consents || [];
      state.status = st;
      state.androidRelease = rel;
      applyThemeTokens();
      await Promise.all([loadHealth(), loadEveryday()]);
    } catch (e) {
      toast(e.message, "err");
    }
  }

  async function loadHealth() {
    try { state.healthItems = (await API.listHealth(state.healthTab)).items || []; }
    catch (e) { toast(e.message, "err"); }
  }
  async function loadEveryday() {
    try { state.everydayItems = (await API.listEveryday(state.everydayTab)).items || []; }
    catch (e) { toast(e.message, "err"); }
  }
  async function savePref(patch, announce = true) {
    try {
      const updated = await API.savePreferences(patch);
      state.prefs = { ...state.prefs, ...updated };
      applyThemeTokens();
      if (announce) toast("Preferences saved", "ok");
      render();
    } catch (e) {
      toast(e.message, "err");
    }
  }

  function openEmergencyModal() {
    openModal("Emergency Assistance (User-Initiated)", `
      <div class="stack">
        <div class="notice notice-err"><strong>Important:</strong> CivicSense never claims an emergency call was placed or responders are on the way automatically.</div>
        <p class="muted" style="margin:0;">Tap below only if you intentionally want your device dialer to open India's emergency number <strong>112</strong>.</p>
        ${state.profile.emergency_contact ? `<div class="list-item"><div><strong>Saved Contact</strong><div class="muted">${esc(state.profile.emergency_contact)}</div></div></div>` : ""}
        <a href="tel:112" class="btn btn-danger btn-block">Open Dialer: Call 112</a>
        <button id="emClose" class="btn btn-block" type="button">I am okay — Close</button>
      </div>
    `, (body) => { body.querySelector("#emClose").onclick = closeModal; });
  }

  function navigate(route) {
    state.route = route;
    $("mobileDrawer").classList.remove("open");
    render();
    if ($("mainContent")) $("mainContent").focus();
  }

  function renderNav() {
    const buildItems = () => {
      let lastGrp = "";
      return NAV_ITEMS.map((item) => {
        const grpHdr = item.group !== lastGrp ? `<div class="nav-group-label">${esc(t(item.group))}</div>` : "";
        lastGrp = item.group;
        const badge = item.badge && state.unread > 0 ? `<span class="nav-badge" aria-label="${state.unread} unread">${state.unread}</span>` : "";
        return `${grpHdr}<button type="button" class="nav-item ${state.route === item.id ? "active" : ""}" data-nav="${item.id}" ${state.route === item.id ? 'aria-current="page"' : ""}>${ICONS[item.icon]}<span>${esc(t(item.id))}</span>${badge}</button>`;
      }).join("");
    };
    const html = buildItems();
    $("desktopNav").innerHTML = html;
    $("mobileDrawerNav").innerHTML = html;
    document.querySelectorAll("[data-nav]").forEach((btn) => {
      btn.onclick = () => navigate(btn.dataset.nav);
    });

    const bottomItems = [
      { id: "home", icon: "home", label: "Home" },
      { id: "ask", icon: "ask", label: "Ask AI" },
      { id: "gov", icon: "gov", label: "Services" },
      { id: "docs", icon: "docs", label: "Docs" },
      { id: "myspace", icon: "myspace", label: "My Space" },
    ];
    $("mobileBottomNav").innerHTML = bottomItems.map((b) =>
      `<button type="button" class="${state.route === b.id ? "active" : ""}" data-bnav="${b.id}" ${state.route === b.id ? 'aria-current="page"' : ""}>${ICONS[b.icon]}<span>${b.label}</span></button>`
    ).join("");
    document.querySelectorAll("[data-bnav]").forEach((btn) => {
      btn.onclick = () => navigate(btn.dataset.bnav);
    });

    const dbLabel = state.status ? `${state.status.db_dialect.toUpperCase()} • ${state.status.ai_status}` : "";
    $("sidebarMeta").textContent = `${state.isGuest ? "Guest Preview" : (state.user ? state.user.email : "Account")}\n${dbLabel}`;
  }

  function readinessDonutSvg(pct) {
    const clamped = Math.max(0, Math.min(100, Number(pct) || 0));
    const r = 34, c = 2 * Math.PI * r;
    const off = c * (1 - clamped / 100);
    return `<svg width="88" height="88" viewBox="0 0 88 88" role="img" aria-label="Document readiness ${clamped}%">
      <circle cx="44" cy="44" r="${r}" fill="none" stroke="var(--border)" stroke-width="10"/>
      <circle cx="44" cy="44" r="${r}" fill="none" stroke="var(--accent)" stroke-width="10" stroke-linecap="round"
        stroke-dasharray="${c.toFixed(1)}" stroke-dashoffset="${off.toFixed(1)}" transform="rotate(-90 44 44)"/>
      <text x="44" y="49" text-anchor="middle" fill="var(--text)" font-size="16" font-weight="800">${clamped}%</text>
    </svg>`;
  }

  function renderHome() {
    const s = state.summary || { journeys: { pending: 0, completed: 0, recent: [] }, documents: { total: 0, required: 0, added: 0, missing: 0, expiring_soon: 0, readiness_percent: 0 }, reminders: { pending: 0, completed: 0, upcoming: [] }, notifications: { unread: 0 }, data_origin: "UNKNOWN" };
    const name = state.isGuest ? "Guest" : (state.profile.display_name || (state.user && state.user.display_name) || "Citizen");
    const themeLabel = (THEME_META.find((m) => m.id === state.prefs.experience_theme) || THEME_META[1]).name;
    const rel = state.androidRelease;
    return `
      <div class="card-hero">
        <div class="stack">
          <div class="row">
            <span class="pill" style="background:rgba(255,207,67,0.22);color:#FFF8D6;border-color:rgba(255,207,67,0.45);">${esc(themeLabel)}</span>
            <span class="pill" style="background:rgba(255,255,255,0.16);color:#FFF;border-color:rgba(255,255,255,0.3);">${esc(state.isGuest ? "Guest Demo Scope" : "Private Account")}</span>
          </div>
          <h2 style="font-size:1.55rem;">Hello, ${esc(name)}</h2>
          <p style="margin:0;opacity:0.92;font-size:0.92rem;">${esc(state.prefs.simple_language ? "Tap a big button below to get help one easy step at a time." : t("tagline"))}</p>
          <div class="row">
            <button class="btn btn-yellow" type="button" data-go="ask">Ask AI Assistant</button>
            <button class="btn" type="button" data-go="gov" style="background:rgba(255,255,255,0.16);color:#FFF;border-color:rgba(255,255,255,0.45);">Government Services</button>
            <button class="btn" type="button" data-go="access" style="background:transparent;color:#FFF;border-color:rgba(255,255,255,0.45);">Accessibility</button>
          </div>
        </div>
        <img src="/static/civic-community-illustration.webp" alt="CivicSense community illustration" style="border-radius:16px;border:2px solid rgba(255,255,255,0.24);width:100%;max-height:190px;object-fit:cover;" />
      </div>

      <div class="grid-4" aria-label="Live summary metrics">
        <div class="card kpi"><span class="tiny">Active Journeys</span><span class="kpi-num">${s.journeys.pending}</span><span class="muted">${s.journeys.completed} completed</span></div>
        <div class="card kpi"><span class="tiny">Document Readiness</span><span class="kpi-num">${s.documents.readiness_percent}%</span><span class="muted">${s.documents.added}/${s.documents.required} required added</span></div>
        <div class="card kpi"><span class="tiny">Pending Reminders</span><span class="kpi-num">${s.reminders.pending}</span><span class="muted">${s.reminders.completed} completed</span></div>
        <div class="card kpi"><span class="tiny">Unread Alerts</span><span class="kpi-num">${s.notifications.unread}</span><span class="muted">In-app CivicPulse</span></div>
      </div>

      <div class="grid-2">
        <div class="card stack">
          <div class="row-between">
            <h3 class="section-title">Document Readiness (Live DB)</h3>
            <button class="btn btn-sm" type="button" data-go="docs">Manage Docs</button>
          </div>
          <div class="donut-wrap">
            ${readinessDonutSvg(s.documents.readiness_percent)}
            <div class="stack" style="gap:4px;">
              <div><strong>${s.documents.total}</strong> total metadata records</div>
              <div class="muted">${s.documents.missing} missing or required • ${s.documents.expiring_soon} expiring within 30 days</div>
              <div class="tiny">Origin: ${esc(s.data_origin)}</div>
            </div>
          </div>
        </div>

        <div class="card stack">
          <div class="row-between">
            <h3 class="section-title">Quick Inclusive Tools</h3>
            <span class="pill pill-teal">${esc(state.status ? state.status.ai_status : "Demo Mode")}</span>
          </div>
          <div class="grid-2" style="gap:8px;">
            <button class="btn" type="button" data-go="aac">AAC Phrase Board</button>
            <button class="btn" type="button" data-go="health">Allergy Check</button>
            <button class="btn" type="button" data-go="everyday">Everyday Bills</button>
            <button class="btn btn-danger" type="button" data-action="emergency">Emergency (112)</button>
          </div>
          <div class="tiny">Android App: ${rel && rel.available ? `<a href="${esc(rel.download_url)}" target="_blank" rel="noopener">Download APK (${esc(rel.version)})</a>` : `<button type="button" class="btn btn-ghost btn-sm" data-go="myspace" style="padding:0;min-height:auto;">View Android APK status →</button>`}</div>
        </div>
      </div>

      <div class="grid-2">
        <div class="card stack">
          <div class="row-between">
            <h3 class="section-title">Recent Service Journeys</h3>
            <button class="btn btn-sm" type="button" data-go="gov">Open All</button>
          </div>
          ${(s.journeys.recent || []).length
            ? s.journeys.recent.map((j) => `<div class="list-item"><div><strong>${esc(j.title)}</strong><div class="tiny">${esc(j.sector)} • ${esc(j.status)} • step ${j.current_step}</div></div><button class="btn btn-sm" type="button" data-go="gov">Resume</button></div>`).join("")
            : `<div class="empty-state">No journeys yet. Start one in Government Services.</div>`}
        </div>

        <div class="card stack">
          <div class="row-between">
            <h3 class="section-title">Upcoming Reminders</h3>
            <button class="btn btn-sm" type="button" data-go="alerts">Open Alerts</button>
          </div>
          ${(s.reminders.upcoming || []).length
            ? s.reminders.upcoming.map((r) => `<div class="list-item"><div><strong>${esc(r.title)}</strong><div class="tiny">${esc(r.category)} • Due ${esc(r.due_at)}</div></div><button class="btn btn-sm btn-accent" type="button" data-rdone="${esc(r.id)}">Complete</button></div>`).join("")
            : `<div class="empty-state">No upcoming reminders. Add one in Notifications & Reminders.</div>`}
        </div>
      </div>
    `;
  }

  function renderAsk() {
    const aiState = state.status ? state.status.ai_status : "Demo Mode";
    const speechServer = state.status && state.status.speech_server_active;
    const browserSpeech = Boolean(window.SpeechRecognition || window.webkitSpeechRecognition);
    return `
      <div class="notice ${aiState === "Connected" ? "notice-ok" : "notice-warn"}">
        <strong>BhashaBridge & AI Provider Status:</strong> AI is running in <strong>${esc(aiState)}</strong>${aiState !== "Connected" ? " (no external Gemini API key configured; deterministic grounded responses active)." : "."}
        Server Speech: <strong>${speechServer ? "Configured" : "Demo/Unavailable"}</strong> • Browser Mic: <strong>${browserSpeech ? "Available (permission required)" : "Not supported in this browser"}</strong>.
      </div>
      <div class="grid-2" style="grid-template-columns:1fr;">
        <div class="card stack">
          <div class="row-between">
            <h2 class="section-title">Ask CivicSense (English / हिन्दी / ગુજરાતી)</h2>
            <label class="tiny" style="display:flex;align-items:center;gap:6px;cursor:pointer;">
              <input type="checkbox" id="storeConvChk" ${state.prefs.store_conversations ? "checked" : ""} /> Save conversation history
            </label>
          </div>
          <div class="chat-log" id="chatLog" aria-live="polite">
            ${state.messages.length
              ? state.messages.map((m) => `<div class="chat-msg ${m.role === "user" ? "chat-user" : "chat-bot"}"><strong>${m.role === "user" ? "You" : "CivicSense"}:</strong> ${esc(m.content)}${m.provider_status ? `<div class="tiny" style="margin-top:4px;">${esc(m.provider_status)}</div>` : ""}</div>`).join("")
              : `<div class="empty-state">Ask about an income certificate, medication reminder, allergy label, or household bill.</div>`}
          </div>
          <div>
            <label class="field-label" for="askInput">Your message (editable transcript)</label>
            <textarea id="askInput" placeholder="e.g. I need help preparing an income certificate checklist...">${esc(state.draftTranscript)}</textarea>
          </div>
          <div class="row">
            <button id="askSendBtn" class="btn btn-primary" type="button">Send Message</button>
            <button id="askVoiceBtn" class="btn" type="button" ${browserSpeech ? "" : "disabled"}>${browserSpeech ? "Voice Input (Browser)" : "Voice Unavailable"}</button>
            <button id="askNewBtn" class="btn btn-sm" type="button">New Conversation</button>
          </div>
          ${state.lastAi ? `
            <div class="card" style="background:var(--surface-alt);">
              <div class="row-between">
                <strong>Latest Evidence-Grounded Guidance</strong>
                <span class="pill pill-teal">${esc(state.lastAi.provider_name)} • ${esc(state.lastAi.status)}</span>
              </div>
              <p style="margin:6px 0;">${esc(state.lastAi.explanation)}</p>
              ${state.lastAi.next_question ? `<div class="notice"><strong>Next step:</strong> ${esc(state.lastAi.next_question)}</div>` : ""}
              ${(state.lastAi.citations || []).map((c) => `<div class="list-item" style="margin-top:8px;"><div><strong>${esc(c.source_id)} — ${esc(c.title)}</strong><div class="tiny">${esc(c.issuer)} • Checked ${esc(c.last_checked)} • ${esc(c.freshness)}</div><div class="muted">${esc(c.excerpt)}</div></div></div>`).join("")}
              <div class="tiny" style="margin-top:8px;">Safety: ${esc(state.lastAi.safety_note)}</div>
            </div>` : ""}
        </div>

        <div class="card stack">
          <h3 class="section-title">Saved Conversation History (${state.sessions.length})</h3>
          ${state.sessions.length
            ? state.sessions.map((s) => `<div class="list-item"><div><strong>Session ${esc(s.id)}</strong><div class="tiny">${esc(s.language.toUpperCase())} • ${esc(s.experience_theme)} • ${esc(s.updated_at.slice(0, 16).replace("T", " "))}</div></div><div class="row"><button class="btn btn-sm" type="button" data-open-ses="${esc(s.id)}">Open</button><button class="btn btn-sm btn-danger" type="button" data-del-ses="${esc(s.id)}">Delete</button></div></div>`).join("")
            : `<div class="empty-state">No saved sessions yet.</div>`}
        </div>
      </div>
    `;
  }

  function renderGov() {
    const q = state.govSearch.toLowerCase();
    const svcs = state.govServices.filter((s) => !q || s.title.toLowerCase().includes(q) || s.category.toLowerCase().includes(q) || s.summary.toLowerCase().includes(q));
    const journeys = state.journeys.filter((j) => !state.journeyFilter || j.status === state.journeyFilter);
    return `
      <div class="notice notice-warn">
        <strong>SERVICE PACK CONFIGURATION REQUIRED (DEMO):</strong> Pathways below are synthetic preparation checklists only. CivicSense does <strong>not</strong> determine official eligibility or submit applications to government portals.
      </div>
      <div class="card stack">
        <div class="row-between">
          <h2 class="section-title">Service Guides & Preparation</h2>
          <input id="govSearchInput" class="input" style="max-width:280px;min-height:40px;" placeholder="Search demo services…" value="${esc(state.govSearch)}" />
        </div>
        <div class="grid-2">
          ${svcs.map((s) => `
            <div class="list-item" style="flex-direction:column;">
              <div class="row-between" style="width:100%;">
                <strong>${esc(s.title)}</strong>
                <span class="pill pill-warn">${esc(s.status)}</span>
              </div>
              <div class="tiny">${esc(s.category)} • ${esc(s.jurisdiction)} • Source: ${esc(s.source_id)}</div>
              <p class="muted" style="margin:4px 0;">${esc(s.summary)}</p>
              <div class="tiny"><strong>Docs:</strong> ${esc((s.required_docs || []).join(", "))}</div>
              <button class="btn btn-primary btn-sm" type="button" data-start-svc="${esc(s.id)}">Start Preparation Journey</button>
            </div>`).join("")}
        </div>
      </div>

      <div class="card stack">
        <div class="row-between">
          <h2 class="section-title">Need2Path — Your Saved Journeys (${journeys.length})</h2>
          <div class="row">
            <select id="jFilter" class="input" style="width:auto;min-height:38px;">
              <option value="">All statuses</option>
              <option value="in_progress" ${state.journeyFilter === "in_progress" ? "selected" : ""}>In Progress</option>
              <option value="paused" ${state.journeyFilter === "paused" ? "selected" : ""}>Paused</option>
              <option value="completed" ${state.journeyFilter === "completed" ? "selected" : ""}>Completed</option>
              <option value="cancelled" ${state.journeyFilter === "cancelled" ? "selected" : ""}>Cancelled</option>
            </select>
            <button id="newJourneyBtn" class="btn btn-accent btn-sm" type="button">+ Custom Journey</button>
          </div>
        </div>
        ${journeys.length ? journeys.map((j) => {
          const steps = j.steps || [];
          const done = steps.filter((st) => st.status === "completed").length;
          const pct = steps.length ? Math.round((done / steps.length) * 100) : 0;
          return `
            <div class="list-item" style="flex-direction:column;">
              <div class="row-between" style="width:100%;">
                <div>
                  <strong>${esc(j.title)}</strong>
                  <div class="tiny">${esc(j.sector)} • ${esc(j.service_code)} • ${done}/${steps.length} steps (${pct}%)</div>
                </div>
                <span class="pill ${j.status === "completed" ? "pill-teal" : j.status === "cancelled" ? "pill-red" : "pill-blue"}">${esc(j.status)}</span>
              </div>
              <div class="bar-track" style="width:100%;"><div class="bar-fill" style="width:${pct}%"></div></div>
              <div class="stack" style="width:100%;gap:6px;">
                ${steps.map((st) => `
                  <div class="row-between" style="padding:6px 8px;border-radius:8px;background:var(--surface-alt);width:100%;">
                    <div>
                      <strong style="font-size:0.84rem;">${st.status === "completed" ? "✓" : "○"} ${esc(st.prompt)}</strong>
                      ${st.answer_text ? `<div class="tiny">Saved note: ${esc(st.answer_text)}</div>` : ""}
                    </div>
                    <button class="btn btn-sm" type="button" data-jstep="${esc(j.id)}|${st.step_index}|${esc(st.prompt)}|${esc(st.answer_text)}">${st.status === "completed" ? "Edit" : "Save Step"}</button>
                  </div>`).join("")}
              </div>
              <div class="row">
                ${j.status === "in_progress" ? `<button class="btn btn-sm" type="button" data-jact="pause|${esc(j.id)}">Pause</button>` : ""}
                ${j.status === "paused" ? `<button class="btn btn-sm" type="button" data-jact="resume|${esc(j.id)}">Resume</button>` : ""}
                ${j.status !== "completed" && j.status !== "cancelled" ? `<button class="btn btn-sm btn-accent" type="button" data-jact="complete|${esc(j.id)}">Complete</button><button class="btn btn-sm" type="button" data-jact="cancel|${esc(j.id)}">Cancel</button>` : ""}
                <button class="btn btn-sm btn-danger" type="button" data-jact="delete|${esc(j.id)}">Delete</button>
              </div>
            </div>`;
        }).join("") : `<div class="empty-state">No journeys match this filter. Start a preparation guide above.</div>`}
      </div>
    `;
  }

  function renderHealth() {
    const labelMap = { medications: "Medications", appointments: "Appointments", allergies: "Saved Allergies" };
    return `
      <div class="notice notice-warn">
        <strong>Health Safety Notice:</strong> Non-diagnostic coordination only. CivicSense does <strong>not</strong> diagnose conditions, adjust dosages, guarantee food safety, or connect to Apple Health / Health Connect.
      </div>
      <div class="card stack">
        <div class="row-between">
          <h2 class="section-title">Care Records (${esc(labelMap[state.healthTab])})</h2>
          <button class="btn btn-danger btn-sm" type="button" data-action="emergency">Emergency (112)</button>
        </div>
        <div class="tab-bar">
          ${Object.entries(labelMap).map(([k, v]) => `<button type="button" class="btn btn-sm ${state.healthTab === k ? "btn-active" : ""}" data-htab="${k}">${v}</button>`).join("")}
        </div>
        <form id="healthAddForm" class="grid-3">
          <input id="hName" class="input" placeholder="${state.healthTab === "medications" ? "Medicine label name" : state.healthTab === "appointments" ? "Appointment title / clinic" : "Declared allergen (e.g. peanut)"}" required />
          <input id="hDetail" class="input" placeholder="${state.healthTab === "medications" ? "Clinician schedule note" : state.healthTab === "appointments" ? "Date & time" : "Severity note (optional)"}" />
          <button class="btn btn-primary" type="submit">Add Record</button>
        </form>
        <div class="stack">
          ${state.healthItems.length ? state.healthItems.map((it) => `
            <div class="list-item">
              <div><strong>${esc(it.name || it.title || "Record")}</strong><div class="tiny">${esc(it.detail || "")}</div></div>
              <button class="btn btn-sm btn-danger" type="button" data-hdel="${esc(it.id)}">Delete</button>
            </div>`).join("") : `<div class="empty-state">No ${esc(labelMap[state.healthTab].toLowerCase())} saved yet.</div>`}
        </div>
      </div>

      <div class="card stack">
        <h3 class="section-title">Allergy Label Text-Match Preflight</h3>
        <form id="allergyForm" class="stack">
          <div>
            <label class="field-label" for="algIngredients">Exact ingredient text from package</label>
            <textarea id="algIngredients" placeholder="Paste ingredients list exactly as printed…" required></textarea>
          </div>
          <div>
            <label class="field-label" for="algList">Declared allergens (comma-separated)</label>
            <input id="algList" class="input" value="peanut, milk, gluten" />
          </div>
          <button class="btn btn-accent" type="submit">Run Text Match Check</button>
        </form>
        ${state.allergyResult ? `
          <div class="notice ${state.allergyResult.verdict === "Declared allergen found" ? "notice-err" : state.allergyResult.verdict === "May contain" || state.allergyResult.verdict === "Unable to verify" ? "notice-warn" : "notice-ok"}">
            <strong>Verdict: ${esc(state.allergyResult.verdict)}</strong>
            ${(state.allergyResult.matched_allergens || []).length ? ` — Matched: ${esc(state.allergyResult.matched_allergens.join(", "))}` : ""}
            <div class="tiny" style="margin-top:4px;">${esc(state.allergyResult.disclaimer)}</div>
          </div>` : ""}
      </div>
    `;
  }

  function renderDocs() {
    const r = state.docReadiness || { total_required: 0, added_count: 0, missing_count: 0, expired_count: 0, needs_review_count: 0, note: "" };
    const pct = r.total_required ? Math.round((r.added_count / r.total_required) * 100) : 0;
    const today = new Date().toISOString().slice(0, 10);
    return `
      <div class="notice notice-warn">
        <strong>DocSense OCR & Storage Status:</strong> OCR is <strong>${esc(state.docMeta.ocr_status === "configured" ? "Configured" : "Not Active (Demo)")}</strong> — no automated extraction is claimed. Permanent binary file uploads require external object storage (metadata tracking only).
      </div>
      <div class="card stack">
        <div class="row-between">
          <div><h2 class="section-title">Document Readiness Checklist</h2><div class="tiny">${esc(r.note)}</div></div>
          <button id="addDocBtn" class="btn btn-primary btn-sm" type="button">+ Add Document</button>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:${pct}%"></div></div>
        <div class="row">
          <span class="pill pill-teal">${r.added_count} Added</span>
          <span class="pill pill-warn">${r.missing_count} Missing / Required</span>
          <span class="pill pill-red">${r.expired_count} Expired</span>
          <span class="pill">${r.needs_review_count} Needs Review</span>
        </div>
        <div class="row">
          <input id="docSearchInput" class="input" style="flex:1;min-width:180px;min-height:40px;" placeholder="Search documents…" value="${esc(state.docSearch)}" />
          <select id="docCatFilter" class="input" style="width:auto;min-height:40px;">
            <option value="">All categories</option>
            ${["General", "Identity", "Address", "Income", "Health", "Education", "Finance"].map((c) => `<option value="${c}" ${state.docCat === c ? "selected" : ""}>${c}</option>`).join("")}
          </select>
          <button id="docFilterBtn" class="btn btn-sm" type="button">Filter</button>
        </div>
        <div class="stack">
          ${state.documents.length ? state.documents.map((d) => {
            const isExp = d.expiry_date && d.expiry_date < today;
            const cls = d.status === "Added" ? "pill-teal" : d.status === "Expired" || isExp ? "pill-red" : "pill-warn";
            return `<div class="list-item">
              <div>
                <strong>${esc(d.title)}</strong>
                <div class="row" style="margin-top:4px;gap:6px;">
                  <span class="pill ${cls}">${esc(d.status)}</span>
                  <span class="pill">${esc(d.category)}</span>
                  <span class="pill">${d.required ? "Required" : "Optional"}</span>
                  ${d.expiry_date ? `<span class="pill ${isExp ? "pill-red" : "pill-blue"}">Expires ${esc(d.expiry_date)}</span>` : ""}
                </div>
                ${d.notes ? `<div class="tiny" style="margin-top:4px;">${esc(d.notes)}</div>` : ""}
              </div>
              <div class="row">
                <button class="btn btn-sm" type="button" data-dedit="${esc(d.id)}">Edit</button>
                <button class="btn btn-sm btn-danger" type="button" data-ddel="${esc(d.id)}">Delete</button>
              </div>
            </div>`;
          }).join("") : `<div class="empty-state">No document records yet. Add identity, address, or health documents to track readiness.</div>`}
        </div>
      </div>
    `;
  }

  function renderEveryday() {
    const labels = { bills: "Bills & Due Dates", tasks: "Daily Tasks", objects: "Find My Object Notes" };
    return `
      <div class="notice">Offline planning records saved to your profile. CivicSense does not process bill payments or track live GPS beacons.</div>
      <div class="card stack">
        <div class="tab-bar">
          ${Object.entries(labels).map(([k, v]) => `<button type="button" class="btn btn-sm ${state.everydayTab === k ? "btn-active" : ""}" data-etab="${k}">${v}</button>`).join("")}
        </div>
        <form id="everydayAddForm" class="grid-3">
          <input id="eTitle" class="input" placeholder="${state.everydayTab === "bills" ? "Bill name (e.g. Electricity)" : state.everydayTab === "tasks" ? "Task description" : "Object name (e.g. Keys)"}" required />
          <input id="eDetail" class="input" placeholder="${state.everydayTab === "bills" ? "Amount / due date" : state.everydayTab === "tasks" ? "Priority / time" : "Last seen location"}" />
          <button class="btn btn-primary" type="submit">Add Item</button>
        </form>
        <div class="stack">
          ${state.everydayItems.length ? state.everydayItems.map((it) => `
            <div class="list-item">
              <div><strong>${esc(it.name || it.title || "Item")}</strong><div class="tiny">${esc(it.detail || "")}</div></div>
              <button class="btn btn-sm btn-danger" type="button" data-edel="${esc(it.id)}">Delete</button>
            </div>`).join("") : `<div class="empty-state">No ${esc(labels[state.everydayTab].toLowerCase())} saved yet.</div>`}
        </div>
      </div>
    `;
  }

  function renderAac() {
    const ttsReady = typeof window.speechSynthesis !== "undefined";
    const lang = state.prefs.language || "en";
    return `
      <div class="notice ${ttsReady ? "notice-ok" : "notice-warn"}">
        <strong>AAC Speech Output:</strong> Browser text-to-speech is <strong>${ttsReady ? "Available" : "Unavailable on this device"}</strong>. Every phrase requires explicit confirmation before speaking aloud.
      </div>
      <div class="card stack">
        <h2 class="section-title">AAC Quick Communication Board (${esc(lang.toUpperCase())})</h2>
        <div class="aac-grid">
          ${state.aacPhrases.map((p) => {
            const text = p[lang] || p.en;
            return `<button type="button" class="aac-tile" data-aac="${esc(text)}">
              <span>${esc(text)}</span>
              <span class="tiny">${esc(lang !== "en" ? p.en : "Tap to enlarge & confirm speech")}</span>
            </button>`;
          }).join("")}
        </div>
      </div>
    `;
  }

  function renderAlerts() {
    return `
      <div class="notice">
        <strong>CivicPulse Delivery Status:</strong> Persistent <strong>in-app notifications</strong> only. OS push delivery is not configured on this deployment.
      </div>
      <div class="grid-2">
        <div class="card stack">
          <div class="row-between">
            <h2 class="section-title">Notifications (${state.unread} unread)</h2>
            <div class="row">
              <label class="tiny" style="display:flex;align-items:center;gap:4px;"><input type="checkbox" id="showArchChk" ${state.showArchived ? "checked" : ""} /> Archived</label>
              <button id="readAllBtn" class="btn btn-sm" type="button">Mark all read</button>
            </div>
          </div>
          ${state.notifications.length ? state.notifications.map((n) => `
            <div class="list-item" style="${n.is_read ? "opacity:0.75;" : "border-left:4px solid var(--accent);"}">
              <div><strong>${esc(n.title)}</strong><div class="muted">${esc(n.body)}</div><div class="tiny">${esc(n.category)} • ${esc(n.delivery_state)}</div></div>
              <div class="row">
                ${!n.is_read ? `<button class="btn btn-sm" type="button" data-nread="${esc(n.id)}">Read</button>` : ""}
                ${!n.archived ? `<button class="btn btn-sm" type="button" data-narch="${esc(n.id)}">Archive</button>` : ""}
                <button class="btn btn-sm btn-danger" type="button" data-ndel="${esc(n.id)}">Delete</button>
              </div>
            </div>`).join("") : `<div class="empty-state">Inbox is empty.</div>`}
        </div>

        <div class="card stack">
          <h2 class="section-title">Reminders (${state.reminders.length})</h2>
          <form id="remForm" class="stack">
            <input id="remTitle" class="input" placeholder="Reminder title" required />
            <div class="grid-2">
              <input id="remDue" class="input" type="datetime-local" value="2027-01-05T09:00" required />
              <select id="remRepeat" class="input">
                <option value="none">No repeat</option>
                <option value="daily">Daily</option>
                <option value="weekly">Weekly</option>
                <option value="monthly">Monthly</option>
              </select>
            </div>
            <input id="remCat" class="input" placeholder="Category (health, bills, documents…)" value="general" />
            <button class="btn btn-primary" type="submit">Create Reminder</button>
          </form>
          ${state.reminders.length ? state.reminders.map((r) => `
            <div class="list-item">
              <div><strong>${esc(r.title)}</strong><div class="tiny">${esc(r.status)} • ${esc(r.category)} • ${esc(r.repeat_rule)} • Due ${esc(r.due_at)}</div></div>
              <div class="row">
                ${r.status === "pending" ? `<button class="btn btn-sm btn-accent" type="button" data-rdone="${esc(r.id)}">Done</button>` : ""}
                <button class="btn btn-sm btn-danger" type="button" data-rdel="${esc(r.id)}">Delete</button>
              </div>
            </div>`).join("") : `<div class="empty-state">No reminders yet.</div>`}
          <div class="card" style="background:var(--surface-alt);">
            <strong style="font-size:0.88rem;">Quiet Hours</strong>
            <div class="grid-2" style="margin-top:6px;">
              <input id="qhStart" class="input" type="time" value="${esc(state.prefs.quiet_hours_start || "")}" aria-label="Quiet hours start" />
              <input id="qhEnd" class="input" type="time" value="${esc(state.prefs.quiet_hours_end || "")}" aria-label="Quiet hours end" />
            </div>
            <button id="saveQhBtn" class="btn btn-sm" style="margin-top:8px;" type="button">Save Quiet Hours</button>
          </div>
        </div>
      </div>
    `;
  }

  function renderSources() {
    return `
      <div class="notice notice-warn">
        <strong>EvidenceLock Registry (DEMO):</strong> Sources below are synthetic demonstration packs, clearly separated from verified government or medical guidance.
      </div>
      <div class="card stack">
        <div class="row-between">
          <h2 class="section-title">Approved Source Registry (${state.sources.length})</h2>
          <div class="row">
            <input id="srcSearch" class="input" style="max-width:260px;min-height:40px;" placeholder="Filter sources…" value="${esc(state.srcSearch)}" />
            <button id="srcSearchBtn" class="btn btn-sm" type="button">Search</button>
          </div>
        </div>
        ${state.sources.map((s) => `
          <div class="list-item" style="flex-direction:column;">
            <div class="row-between" style="width:100%;">
              <strong>${esc(s.source_id)} — ${esc(s.title)}</strong>
              <span class="pill pill-warn">${esc(s.freshness)}</span>
            </div>
            <div class="tiny">${esc(s.issuer)} • ${esc(s.jurisdiction)} • Version ${esc(s.version_date)} • Last checked ${esc(s.last_checked)}</div>
            <p class="muted" style="margin:4px 0;">${esc(s.excerpt)}</p>
            <button class="btn btn-sm" type="button" data-src-rep="${esc(s.source_id)}">Report an Issue</button>
          </div>`).join("")}
      </div>
    `;
  }

  function renderAccess() {
    const p = state.prefs;
    return `
      <div class="card stack">
        <h2 class="section-title">Choose Your Experience Theme (Saved to Account)</h2>
        <p class="muted" style="margin:0;">All three themes share the exact same backend, records, and safety protections. Change anytime.</p>
        <div class="grid-3">
          ${THEME_META.map((m) => `
            <button type="button" class="theme-card ${p.experience_theme === m.id ? "active" : ""}" data-theme-pick="${m.id}">
              <div class="theme-swatch-row">${m.swatches.map((c) => `<span class="swatch" style="background:${c};"></span>`).join("")}</div>
              <strong style="text-align:left;font-size:1rem;">${esc(m.name)}</strong>
              <span class="tiny" style="text-align:left;">${esc(m.desc)}</span>
              <span class="pill ${p.experience_theme === m.id ? "pill-teal" : ""}">${p.experience_theme === m.id ? "Active Theme" : "Select Theme"}</span>
            </button>`).join("")}
        </div>
      </div>

      <div class="card stack">
        <h2 class="section-title">AccessCore — Platform-Wide Accessibility Controls</h2>
        <div class="grid-2">
          <div>
            <label class="field-label" for="accFontScale">Font Scale: <strong id="accFontVal">${Math.round((p.font_scale || 1) * 100)}%</strong></label>
            <input id="accFontScale" type="range" min="0.9" max="1.6" step="0.05" value="${p.font_scale || 1}" style="width:100%;" />
          </div>
          <div>
            <label class="field-label" for="accLang">Application Language</label>
            <select id="accLang" class="input">
              <option value="en" ${p.language === "en" ? "selected" : ""}>English (EN)</option>
              <option value="hi" ${p.language === "hi" ? "selected" : ""}>हिन्दी (Hindi)</option>
              <option value="gu" ${p.language === "gu" ? "selected" : ""}>ગુજરાતી (Gujarati)</option>
            </select>
          </div>
          <div>
            <label class="field-label" for="accAppearance">Appearance</label>
            <select id="accAppearance" class="input">
              <option value="light" ${p.appearance === "light" ? "selected" : ""}>Light</option>
              <option value="dark" ${p.appearance === "dark" ? "selected" : ""}>Dark</option>
              <option value="system" ${p.appearance === "system" ? "selected" : ""}>Follow System</option>
            </select>
          </div>
          <div>
            <label class="field-label" for="accSurface">Surface Contrast Mode</label>
            <select id="accSurface" class="input">
              <option value="adaptive_glass" ${p.surface_mode === "adaptive_glass" ? "selected" : ""}>Adaptive Glass</option>
              <option value="solid" ${p.surface_mode === "solid" ? "selected" : ""}>Solid Cards</option>
              <option value="high_contrast" ${p.surface_mode === "high_contrast" ? "selected" : ""}>High Contrast (WCAG)</option>
            </select>
          </div>
          <div>
            <label class="field-label" for="accDensity">Card Density</label>
            <select id="accDensity" class="input">
              <option value="compact" ${p.card_density === "compact" ? "selected" : ""}>Compact</option>
              <option value="comfortable" ${p.card_density === "comfortable" ? "selected" : ""}>Comfortable</option>
              <option value="spacious" ${p.card_density === "spacious" ? "selected" : ""}>Spacious</option>
            </select>
          </div>
        </div>
        <div class="grid-3">
          <label class="list-item" style="cursor:pointer;"><input type="checkbox" id="accMotion" ${p.reduced_motion ? "checked" : ""} /> <span>Reduced Motion</span></label>
          <label class="list-item" style="cursor:pointer;"><input type="checkbox" id="accTransp" ${p.reduced_transparency ? "checked" : ""} /> <span>Reduced Transparency</span></label>
          <label class="list-item" style="cursor:pointer;"><input type="checkbox" id="accSimple" ${p.simple_language ? "checked" : ""} /> <span>Simple-Language Mode</span></label>
        </div>
      </div>
    `;
  }

  function renderMySpace() {
    const rel = state.androidRelease || {};
    return `
      <div class="grid-2">
        <div class="card stack">
          <h2 class="section-title">Profile & Emergency Info</h2>
          <form id="profileForm" class="stack">
            <div><label class="field-label" for="profName">Display Name</label><input id="profName" class="input" value="${esc(state.profile.display_name || (state.user && state.user.display_name) || "")}" /></div>
            <div><label class="field-label" for="profEmerg">Trusted Emergency Contact</label><input id="profEmerg" class="input" placeholder="Name & phone (stored privately)" value="${esc(state.profile.emergency_contact || "")}" /></div>
            <div><label class="field-label" for="profHosp">Preferred Hospital / Clinic</label><input id="profHosp" class="input" value="${esc(state.profile.preferred_hospital || "")}" /></div>
            <button class="btn btn-primary" type="submit">Save Profile</button>
          </form>
        </div>

        <div class="card stack">
          <h2 class="section-title">Android Application (Native Qt 6 / QML)</h2>
          <div class="row">
            <span class="pill pill-blue">${esc(rel.architecture || "arm64-v8a")}</span>
            <span class="pill pill-warn">${esc(rel.build_type || "Debug (Testing Build)")}</span>
            <span class="pill">${esc(rel.version || "2.0.0-debug")}</span>
          </div>
          <p class="muted" style="margin:0;">${esc(rel.release_notes || "Genuine native C++20 / Qt 6.12 / QML Android app.")}</p>
          ${rel.file_size ? `<div class="tiny"><strong>File Size:</strong> ${esc(rel.file_size)}</div>` : ""}
          ${rel.sha256 ? `<div class="tiny" style="word-break:break-all;"><strong>SHA-256:</strong> <code>${esc(rel.sha256)}</code></div>` : ""}
          ${rel.available && rel.download_url
            ? `<a class="btn btn-accent btn-block" href="${esc(rel.download_url)}" target="_blank" rel="noopener">Download Android APK</a>`
            : `<div class="notice notice-warn">Publish the built APK as a GitHub Release asset and set <code>APK_DOWNLOAD_URL</code> in server environment variables to enable the direct download button.</div>`}
          <div class="tiny">Install guide: Copy APK to Android device → allow installs from your browser/file manager → open APK. Debug builds are for testing only.</div>
        </div>
      </div>

      <div class="card stack">
        <h2 class="section-title">Privacy Controls, Export & Connected Devices</h2>
        <div class="row">
          <button id="exportBtn" class="btn" type="button">Export My Data (JSON)</button>
          <button id="wipeBtn" class="btn btn-danger" type="button">Clear My Saved Data</button>
          ${!state.isGuest ? `<button id="delAcctBtn" class="btn btn-danger" type="button">Delete Account</button>` : ""}
        </div>
        <h3 class="section-title" style="margin-top:8px;">Hardware & Companion Devices (Status)</h3>
        <div class="grid-3">
          ${state.devices.map((d) => `<div class="list-item" style="flex-direction:column;gap:4px;"><strong>${esc(d.name)}</strong><span class="pill ${d.simulated ? "pill-warn" : "pill-teal"}">${esc(d.connection)}</span><span class="tiny">${esc(d.permission)}${d.simulated ? " • Demo scaffold" : ""}</span></div>`).join("")}
        </div>
      </div>
    `;
  }

  function render() {
    applyThemeTokens();
    renderNav();
    $("topbarTitle").textContent = t(state.route);
    $("topbarSub").textContent = `${state.isGuest ? "Guest Preview (Demo Scope)" : (state.user ? state.user.email : "Signed in")} • ${state.prefs.language.toUpperCase()} • ${state.status ? state.status.data_origin : ""}`;

    const views = {
      home: renderHome, ask: renderAsk, gov: renderGov, health: renderHealth,
      docs: renderDocs, everyday: renderEveryday, aac: renderAac,
      alerts: renderAlerts, sources: renderSources, access: renderAccess, myspace: renderMySpace,
    };
    $("mainContent").innerHTML = (views[state.route] || renderHome)();
    bindRouteEvents();
  }

  function bindRouteEvents() {
    document.querySelectorAll("[data-go]").forEach((b) => (b.onclick = () => navigate(b.dataset.go)));
    document.querySelectorAll("[data-action='emergency']").forEach((b) => (b.onclick = openEmergencyModal));

    // Reminders complete / delete (shared on Home & Alerts)
    document.querySelectorAll("[data-rdone]").forEach((b) => (b.onclick = async () => {
      try { await API.completeReminder(b.dataset.rdone); toast("Reminder completed", "ok"); await loadAllData(); render(); }
      catch (e) { toast(e.message, "err"); }
    }));
    document.querySelectorAll("[data-rdel]").forEach((b) => (b.onclick = async () => {
      try { await API.deleteReminder(b.dataset.rdel); toast("Reminder deleted"); await loadAllData(); render(); }
      catch (e) { toast(e.message, "err"); }
    }));

    // Ask AI
    if ($("askSendBtn")) $("askSendBtn").onclick = async () => {
      const msg = $("askInput").value.trim();
      if (!msg) return toast("Please enter a message.", "err");
      $("askSendBtn").disabled = true;
      try {
        const res = await API.sendMessage({
          message: msg, session_id: state.activeSessionId,
          language: state.prefs.language, experience_theme: state.prefs.experience_theme,
        });
        state.draftTranscript = "";
        state.lastAi = res.response;
        if (res.session_id && res.stored) {
          state.activeSessionId = res.session_id;
          state.messages = (await API.listMessages(res.session_id)).items || [];
        } else {
          state.messages = [...state.messages, { role: "user", content: msg }, { role: "assistant", content: res.response.summary, provider_status: res.response.status }];
        }
        state.sessions = (await API.listSessions()).items || [];
        render();
      } catch (e) { toast(e.message, "err"); $("askSendBtn").disabled = false; }
    };
    if ($("askVoiceBtn")) $("askVoiceBtn").onclick = () => {
      const Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (!Rec) return toast("Speech recognition unavailable.", "err");
      const rec = new Rec();
      rec.lang = state.prefs.language === "hi" ? "hi-IN" : state.prefs.language === "gu" ? "gu-IN" : "en-IN";
      rec.onresult = (ev) => {
        const txt = ev.results[0][0].transcript;
        state.draftTranscript = txt;
        if ($("askInput")) $("askInput").value = txt;
        toast("Transcript captured — review and edit before sending.", "ok");
      };
      rec.onerror = () => toast("Voice input cancelled or microphone permission denied.", "err");
      rec.start();
    };
    if ($("askNewBtn")) $("askNewBtn").onclick = () => { state.activeSessionId = null; state.messages = []; state.lastAi = null; render(); };
    if ($("storeConvChk")) $("storeConvChk").onchange = (e) => savePref({ store_conversations: e.target.checked });
    document.querySelectorAll("[data-open-ses]").forEach((b) => (b.onclick = async () => {
      try {
        state.activeSessionId = b.dataset.openSes;
        state.messages = (await API.listMessages(state.activeSessionId)).items || [];
        render();
      } catch (e) { toast(e.message, "err"); }
    }));
    document.querySelectorAll("[data-del-ses]").forEach((b) => (b.onclick = async () => {
      try {
        await API.deleteSession(b.dataset.delSes);
        if (state.activeSessionId === b.dataset.delSes) { state.activeSessionId = null; state.messages = []; }
        state.sessions = (await API.listSessions()).items || [];
        toast("Session deleted"); render();
      } catch (e) { toast(e.message, "err"); }
    }));

    // Gov & Journeys
    if ($("govSearchInput")) $("govSearchInput").oninput = (e) => { state.govSearch = e.target.value; render(); };
    if ($("jFilter")) $("jFilter").onchange = (e) => { state.journeyFilter = e.target.value; render(); };
    document.querySelectorAll("[data-start-svc]").forEach((b) => (b.onclick = async () => {
      const svc = state.govServices.find((x) => x.id === b.dataset.startSvc);
      if (!svc) return;
      try {
        await API.createJourney({ sector: "government", service_code: svc.id, title: svc.title, steps: svc.steps || ["Review requirements", "Prepare documents", "Verify checklist"] });
        toast("Preparation journey started", "ok");
        await loadAllData(); render();
      } catch (e) { toast(e.message, "err"); }
    }));
    if ($("newJourneyBtn")) $("newJourneyBtn").onclick = () => openModal("New Preparation Journey", `
      <form id="njForm" class="stack">
        <input id="njTitle" class="input" placeholder="Journey title" required />
        <select id="njSector" class="input"><option value="government">Government</option><option value="health">Health</option><option value="everyday">Everyday</option></select>
        <input id="njCode" class="input" placeholder="Service code (e.g. CUSTOM)" value="CUSTOM" required />
        <button class="btn btn-primary" type="submit">Create Journey</button>
      </form>`, (body) => {
        body.querySelector("#njForm").onsubmit = async (ev) => {
          ev.preventDefault();
          try {
            await API.createJourney({ title: body.querySelector("#njTitle").value.trim(), sector: body.querySelector("#njSector").value, service_code: body.querySelector("#njCode").value.trim() });
            closeModal(); toast("Journey created", "ok"); await loadAllData(); render();
          } catch (e) { toast(e.message, "err"); }
        };
      });
    document.querySelectorAll("[data-jstep]").forEach((b) => (b.onclick = () => {
      const [jid, idx, prompt, prev] = b.dataset.jstep.split("|");
      openModal("Update Journey Step", `
        <form id="jsForm" class="stack">
          <p style="margin:0;"><strong>${esc(prompt)}</strong></p>
          <textarea id="jsAns" placeholder="Enter your note or confirmation…">${esc(prev)}</textarea>
          <button class="btn btn-primary" type="submit">Save Step as Completed</button>
        </form>`, (body) => {
          body.querySelector("#jsForm").onsubmit = async (ev) => {
            ev.preventDefault();
            try {
              await API.saveJourneyStep(jid, { step_index: Number(idx), answer_text: body.querySelector("#jsAns").value.trim(), status: "completed" });
              closeModal(); toast("Step saved", "ok"); await loadAllData(); render();
            } catch (e) { toast(e.message, "err"); }
          };
        });
    }));
    document.querySelectorAll("[data-jact]").forEach((b) => (b.onclick = async () => {
      const [act, jid] = b.dataset.jact.split("|");
      try {
        if (act === "pause") await API.pauseJourney(jid);
        else if (act === "resume") await API.resumeJourney(jid);
        else if (act === "complete") await API.completeJourney(jid);
        else if (act === "cancel") await API.cancelJourney(jid);
        else if (act === "delete") await API.deleteJourney(jid);
        toast(`Journey ${act}d`, "ok"); await loadAllData(); render();
      } catch (e) { toast(e.message, "err"); }
    }));

    // Health
    document.querySelectorAll("[data-htab]").forEach((b) => (b.onclick = async () => { state.healthTab = b.dataset.htab; await loadHealth(); render(); }));
    if ($("healthAddForm")) $("healthAddForm").onsubmit = async (ev) => {
      ev.preventDefault();
      try {
        await API.addHealth(state.healthTab, { name: $("hName").value.trim(), detail: $("hDetail").value.trim() });
        toast("Record added", "ok"); await loadHealth(); render();
      } catch (e) { toast(e.message, "err"); }
    };
    document.querySelectorAll("[data-hdel]").forEach((b) => (b.onclick = async () => {
      try { await API.deleteHealth(state.healthTab, b.dataset.hdel); toast("Deleted"); await loadHealth(); render(); }
      catch (e) { toast(e.message, "err"); }
    }));
    if ($("allergyForm")) $("allergyForm").onsubmit = async (ev) => {
      ev.preventDefault();
      try {
        const list = $("algList").value.split(",").map((x) => x.trim()).filter(Boolean);
        state.allergyResult = await API.allergyPreflight($("algIngredients").value, list);
        render();
      } catch (e) { toast(e.message, "err"); }
    };

    // Documents
    const openDocModal = (doc = null) => openModal(doc ? "Edit Document" : "Add Document", `
      <form id="dmForm" class="stack">
        <input id="dmTitle" class="input" placeholder="Document title" value="${esc(doc ? doc.title : "")}" required />
        <div class="grid-2">
          <select id="dmCat" class="input">${["General", "Identity", "Address", "Income", "Health", "Education", "Finance"].map((c) => `<option ${doc && doc.category === c ? "selected" : ""}>${c}</option>`).join("")}</select>
          <select id="dmStat" class="input">${["Required", "Added", "Missing", "Expired", "Unclear", "Needs Review"].map((s) => `<option ${doc && doc.status === s ? "selected" : ""}>${s}</option>`).join("")}</select>
        </div>
        <div class="grid-2">
          <label class="list-item" style="cursor:pointer;"><input type="checkbox" id="dmReq" ${!doc || doc.required ? "checked" : ""} /> Required</label>
          <input id="dmExp" class="input" type="date" value="${esc(doc && doc.expiry_date ? doc.expiry_date : "")}" aria-label="Expiry date" />
        </div>
        <textarea id="dmNotes" placeholder="Notes (optional)">${esc(doc ? doc.notes : "")}</textarea>
        <button class="btn btn-primary" type="submit">${doc ? "Update Document" : "Save Document"}</button>
      </form>`, (body) => {
        body.querySelector("#dmForm").onsubmit = async (ev) => {
          ev.preventDefault();
          const payload = {
            title: body.querySelector("#dmTitle").value.trim(),
            category: body.querySelector("#dmCat").value,
            status: body.querySelector("#dmStat").value,
            required: body.querySelector("#dmReq").checked,
            expiry_date: body.querySelector("#dmExp").value || null,
            notes: body.querySelector("#dmNotes").value.trim(),
          };
          try {
            if (doc) await API.updateDocument(doc.id, payload);
            else await API.createDocument(payload);
            closeModal(); toast("Document saved", "ok"); await loadAllData(); render();
          } catch (e) { toast(e.message, "err"); }
        };
      });
    if ($("addDocBtn")) $("addDocBtn").onclick = () => openDocModal(null);
    document.querySelectorAll("[data-dedit]").forEach((b) => (b.onclick = () => openDocModal(state.documents.find((d) => d.id === b.dataset.dedit))));
    document.querySelectorAll("[data-ddel]").forEach((b) => (b.onclick = async () => {
      try { await API.deleteDocument(b.dataset.ddel); toast("Document deleted"); await loadAllData(); render(); }
      catch (e) { toast(e.message, "err"); }
    }));
    if ($("docFilterBtn")) $("docFilterBtn").onclick = async () => {
      state.docSearch = $("docSearchInput").value.trim();
      state.docCat = $("docCatFilter").value;
      const res = await API.listDocuments(state.docSearch, state.docCat);
      state.documents = res.items || []; state.docReadiness = res.readiness || null; render();
    };

    // Everyday
    document.querySelectorAll("[data-etab]").forEach((b) => (b.onclick = async () => { state.everydayTab = b.dataset.etab; await loadEveryday(); render(); }));
    if ($("everydayAddForm")) $("everydayAddForm").onsubmit = async (ev) => {
      ev.preventDefault();
      try {
        await API.addEveryday(state.everydayTab, { name: $("eTitle").value.trim(), detail: $("eDetail").value.trim() });
        toast("Item saved", "ok"); await loadEveryday(); render();
      } catch (e) { toast(e.message, "err"); }
    };
    document.querySelectorAll("[data-edel]").forEach((b) => (b.onclick = async () => {
      try { await API.deleteEveryday(state.everydayTab, b.dataset.edel); toast("Item deleted"); await loadEveryday(); render(); }
      catch (e) { toast(e.message, "err"); }
    }));

    // AAC
    document.querySelectorAll("[data-aac]").forEach((b) => (b.onclick = () => {
      const phrase = b.dataset.aac;
      const ttsReady = typeof window.speechSynthesis !== "undefined";
      openModal("Communication Spotlight", `
        <div class="stack" style="text-align:center;">
          <div style="font-size:1.7rem;font-weight:800;padding:24px 12px;background:var(--surface-alt);border-radius:16px;">${esc(phrase)}</div>
          <button id="aacSpeak" class="btn btn-primary btn-block" type="button" ${ttsReady ? "" : "disabled"}>${ttsReady ? "Confirm & Speak Aloud (TTS)" : "TTS Unavailable in Browser"}</button>
          <button id="aacClose" class="btn btn-block" type="button">Close</button>
        </div>`, (body) => {
          body.querySelector("#aacClose").onclick = closeModal;
          if (ttsReady) body.querySelector("#aacSpeak").onclick = () => {
            const u = new SpeechSynthesisUtterance(phrase);
            u.lang = state.prefs.language === "hi" ? "hi-IN" : state.prefs.language === "gu" ? "gu-IN" : "en-IN";
            window.speechSynthesis.speak(u);
          };
        });
    }));

    // Alerts
    if ($("showArchChk")) $("showArchChk").onchange = async (e) => { state.showArchived = e.target.checked; await loadAllData(); render(); };
    if ($("readAllBtn")) $("readAllBtn").onclick = async () => { await API.markAllNotificationsRead(); toast("All marked read", "ok"); await loadAllData(); render(); };
    document.querySelectorAll("[data-nread]").forEach((b) => (b.onclick = async () => { await API.markNotificationRead(b.dataset.nread); await loadAllData(); render(); }));
    document.querySelectorAll("[data-narch]").forEach((b) => (b.onclick = async () => { await API.archiveNotification(b.dataset.narch); await loadAllData(); render(); }));
    document.querySelectorAll("[data-ndel]").forEach((b) => (b.onclick = async () => { await API.deleteNotification(b.dataset.ndel); await loadAllData(); render(); }));
    if ($("remForm")) $("remForm").onsubmit = async (ev) => {
      ev.preventDefault();
      try {
        await API.createReminder({ title: $("remTitle").value.trim(), due_at: $("remDue").value, repeat_rule: $("remRepeat").value, category: $("remCat").value.trim() || "general" });
        toast("Reminder created", "ok"); await loadAllData(); render();
      } catch (e) { toast(e.message, "err"); }
    };
    if ($("saveQhBtn")) $("saveQhBtn").onclick = () => savePref({ quiet_hours_start: $("qhStart").value || null, quiet_hours_end: $("qhEnd").value || null });

    // Sources
    if ($("srcSearchBtn")) $("srcSearchBtn").onclick = async () => {
      state.srcSearch = $("srcSearch").value.trim();
      state.sources = (await API.searchEvidence(state.srcSearch)).items || []; render();
    };
    document.querySelectorAll("[data-src-rep]").forEach((b) => (b.onclick = () => openModal("Report Source Issue", `
      <form id="srForm" class="stack">
        <div class="tiny">Source ID: <strong>${esc(b.dataset.srcRep)}</strong></div>
        <textarea id="srNote" placeholder="Describe the issue or outdated information…" required minlength="3"></textarea>
        <button class="btn btn-primary" type="submit">Submit Report</button>
      </form>`, (body) => {
        body.querySelector("#srForm").onsubmit = async (ev) => {
          ev.preventDefault();
          try { await API.reportEvidence(b.dataset.srcRep, body.querySelector("#srNote").value.trim()); closeModal(); toast("Issue report saved", "ok"); }
          catch (e) { toast(e.message, "err"); }
        };
      })));

    // Accessibility
    document.querySelectorAll("[data-theme-pick]").forEach((b) => (b.onclick = () => savePref({ experience_theme: b.dataset.themePick })));
    if ($("accFontScale")) $("accFontScale").oninput = (e) => { $("accFontVal").textContent = Math.round(e.target.value * 100) + "%"; document.documentElement.style.setProperty("--font-scale", e.target.value); };
    if ($("accFontScale")) $("accFontScale").onchange = (e) => savePref({ font_scale: Number(e.target.value) });
    if ($("accLang")) $("accLang").onchange = (e) => savePref({ language: e.target.value });
    if ($("accAppearance")) $("accAppearance").onchange = (e) => savePref({ appearance: e.target.value });
    if ($("accSurface")) $("accSurface").onchange = (e) => savePref({ surface_mode: e.target.value });
    if ($("accDensity")) $("accDensity").onchange = (e) => savePref({ card_density: e.target.value });
    if ($("accMotion")) $("accMotion").onchange = (e) => savePref({ reduced_motion: e.target.checked });
    if ($("accTransp")) $("accTransp").onchange = (e) => savePref({ reduced_transparency: e.target.checked });
    if ($("accSimple")) $("accSimple").onchange = (e) => savePref({ simple_language: e.target.checked });

    // My Space
    if ($("profileForm")) $("profileForm").onsubmit = async (ev) => {
      ev.preventDefault();
      try {
        const res = await API.saveProfile({ display_name: $("profName").value.trim(), emergency_contact: $("profEmerg").value.trim(), preferred_hospital: $("profHosp").value.trim() });
        state.profile = res.profile || state.profile;
        toast("Profile updated", "ok"); render();
      } catch (e) { toast(e.message, "err"); }
    };
    if ($("exportBtn")) $("exportBtn").onclick = async () => {
      try {
        const data = await API.exportData();
        const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a"); a.href = url; a.download = "civicsense-export.json"; a.click(); URL.revokeObjectURL(url);
        toast("Export downloaded", "ok");
      } catch (e) { toast(e.message, "err"); }
    };
    if ($("wipeBtn")) $("wipeBtn").onclick = () => openModal("Clear All Saved Data", `
      <div class="stack">
        <div class="notice notice-err">This permanently deletes your saved journeys, documents, reminders, notifications, conversations, and health/everyday records.</div>
        <button id="confirmWipe" class="btn btn-danger btn-block" type="button">Yes, permanently delete my records</button>
      </div>`, (body) => {
        body.querySelector("#confirmWipe").onclick = async () => {
          try { await API.deleteAllData(); closeModal(); toast("Records cleared", "ok"); await loadAllData(); render(); }
          catch (e) { toast(e.message, "err"); }
        };
      });
    if ($("delAcctBtn")) $("delAcctBtn").onclick = () => openModal("Delete Account", `
      <div class="stack">
        <div class="notice notice-err">This permanently deletes your CivicSense account and all associated records.</div>
        <button id="confirmDelAcct" class="btn btn-danger btn-block" type="button">Yes, permanently delete my account</button>
      </div>`, (body) => {
        body.querySelector("#confirmDelAcct").onclick = async () => {
          try { await API.deleteAccount(); API.setAccessToken(null); state.user = null; closeModal(); showView("auth"); toast("Account deleted", "ok"); }
          catch (e) { toast(e.message, "err"); }
        };
      });
  }

  // --- Wire Static Shell Controls ---
  $("skipSplash").onclick = () => showView("auth");
  $("modalCloseBtn").onclick = closeModal;
  $("modalBackdrop").onclick = (e) => { if (e.target === $("modalBackdrop")) closeModal(); };
  $("menuOpenBtn").onclick = () => $("mobileDrawer").classList.add("open");
  $("menuCloseBtn").onclick = () => $("mobileDrawer").classList.remove("open");
  $("mobileDrawer").onclick = (e) => { if (e.target === $("mobileDrawer")) $("mobileDrawer").classList.remove("open"); };
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") { closeModal(); $("mobileDrawer").classList.remove("open"); } });

  $("quickLang").onchange = (e) => savePref({ language: e.target.value });
  $("quickTheme").onchange = (e) => savePref({ experience_theme: e.target.value });

  $("togglePw").onclick = () => {
    const f = $("authPass");
    f.type = f.type === "password" ? "text" : "password";
    $("togglePw").textContent = f.type === "password" ? "Show password" : "Hide password";
  };
  $("modeToggleBtn").onclick = () => {
    state.authMode = state.authMode === "login" ? "register" : "login";
    const reg = state.authMode === "register";
    $("nameWrap").style.display = reg ? "block" : "none";
    $("authHeading").textContent = reg ? "Create your account" : "Welcome back";
    $("authSubmit").textContent = reg ? "Create account →" : "Sign in securely →";
    $("modeToggleBtn").textContent = reg ? "Already have an account?" : "Create account";
    setAuthMsg(reg ? "Create a private account protected by Argon2id hashing." : "Sign in to access your private CivicSense space.");
  };
  $("forgotBtn").onclick = async () => {
    const email = $("authEmail").value.trim() || "user@example.com";
    try {
      const out = await API.requestPasswordReset(email);
      setAuthMsg(out.message, out.email_delivery === "unavailable" ? "warn" : "ok");
    } catch (e) { setAuthMsg(e.message, "err"); }
  };
  $("authForm").onsubmit = async (ev) => {
    ev.preventDefault();
    const email = $("authEmail").value.trim(), password = $("authPass").value;
    if (!email || !email.includes("@")) return setAuthMsg("Please enter a valid email address.", "err");
    if (password.length < 8) return setAuthMsg("Password must be at least 8 characters.", "err");
    $("authSubmit").disabled = true;
    try {
      if (state.authMode === "register") {
        const display_name = $("authName").value.trim() || email.split("@")[0];
        const reg = await API.register({ display_name, email, password });
        setAuthMsg(reg.message + " Signing you in…", "ok");
      }
      const res = await API.login({ email, password, remember_device: $("authRemember").checked });
      state.user = res.user;
      state.isGuest = false;
      if (res.session && res.session.access_token) API.setAccessToken(res.session.access_token);
      await loadAllData();
      showView("app");
      render();
    } catch (e) {
      setAuthMsg(e.message, "err");
    } finally {
      $("authSubmit").disabled = false;
    }
  };
  $("guestBtn").onclick = async () => {
    API.setAccessToken(null);
    state.user = null;
    state.isGuest = true;
    await loadAllData();
    showView("app");
    render();
  };
  $("signOutBtn").onclick = async () => {
    try { await API.logout(); } catch (_) {}
    API.setAccessToken(null);
    state.user = null;
    state.isGuest = false;
    showView("auth");
  };
  API.onAuthExpired(() => {
    state.user = null;
    toast("Your session expired. Please sign in again.", "err");
    showView("auth");
  });

  runStartup();
})();
