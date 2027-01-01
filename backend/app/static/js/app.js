/* CivicSense Access v7.0 — Editorial, Cinematic & Accessible Web Controller
 * Connects strictly to FastAPI endpoints via window.CivicAPI.
 * Signature page-burning transitions via window.CivicMotion.
 * Unified SVG line icons via window.CivicIcons.
 */
(() => {
  const I = window.CivicIcons;
  const M = window.CivicMotion;
  const API = window.CivicAPI;

  const I18N = {
    en: {
      home: "Home Dashboard", ask: "AI Assistant", gov: "Government Services",
      health: "Health & Wellness", docs: "Documents", everyday: "Everyday Life",
      aac: "AAC Communication", alerts: "Notifications", myspace: "My Space & App",
      access: "Accessibility", sources: "EvidenceLock", eeg: "EEG Research Demo",
      groupCore: "Workspace", groupServices: "Services & Care", groupTools: "Access & Trust",
      tagline: "Technology should adapt to people — not make people adapt to technology.",
    },
    hi: {
      home: "होम डैशबोर्ड", ask: "AI सहायक", gov: "सरकारी सेवाएँ",
      health: "स्वास्थ्य व देखभाल", docs: "दस्तावेज़", everyday: "दैनिक जीवन",
      aac: "AAC संवाद", alerts: "सूचनाएँ व रिमाइंडर", myspace: "मेरा स्थान व ऐप",
      access: "सुलभता सेटिंग्स", sources: "EvidenceLock", eeg: "EEG अनुसंधान डेमो",
      groupCore: "कार्यक्षेत्र", groupServices: "सेवाएँ व देखभाल", groupTools: "सुलभता व विश्वास",
      tagline: "तकनीक को लोगों के अनुसार ढलना चाहिए — लोगों को तकनीक के अनुसार नहीं।",
    },
    gu: {
      home: "હોમ ડેશબોર્ડ", ask: "AI સહાયક", gov: "સરકારી સેવાઓ",
      health: "આરોગ્ય અને સંભાળ", docs: "દસ્તાવેજો", everyday: "દૈનિક જીવન",
      aac: "AAC સંવાદ", alerts: "સૂચનાઓ અને રિમાઇન્ડર", myspace: "મારી જગ્યા અને એપ",
      access: "સુલભતા સેટિંગ્સ", sources: "EvidenceLock", eeg: "EEG સંશોધન ડેમો",
      groupCore: "કાર્યક્ષેત્ર", groupServices: "સેવાઓ અને સંભાળ", groupTools: "સુલભતા અને વિશ્વાસ",
      tagline: "ટેક્નોલોજીએ લોકોને અનુરૂપ બનવું જોઈએ — લોકોએ ટેક્નોલોજીને નહીં.",
    },
  };

  const THEME_META = [
    {
      id: "kids_play", name: "Kids Play & Discover",
      desc: "Warm honey & apricot studio with #6B432E cocoa rail, #C46B48 terracotta & tactile rims.",
      wf: { bg: "#FBF3E8", bar: "#6B432E", hero: "linear-gradient(120deg,#6B432E,#D49B54)", card: "#FFFCF7", dot: "#F2BA63" },
    },
    {
      id: "everyday_life", name: "Everyday Life",
      desc: "Authentic MynU ceramic palette: #F6F0E8 cream, #27231F ink rail & #D49B54 honey active pill.",
      wf: { bg: "#F6F0E8", bar: "#27231F", hero: "linear-gradient(120deg,#27231F,#6B432E)", card: "#FFFCF7", dot: "#D49B54" },
    },
    {
      id: "wonderland", name: "Wonderland Experience",
      desc: "Sage & linen sanctuary with #FBF8F1 warm ivory, #3B4636 sage rail & #E6C9B8 blush highlights.",
      wf: { bg: "#FBF8F1", bar: "#3B4636", hero: "linear-gradient(120deg,#3B4636,#89967C)", card: "#FFFCF7", dot: "#E6C9B8" },
    },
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
    { id: "eeg", icon: "activity", group: "groupTools" },
  ];

  const MAJOR_BURN_ROUTES = new Set(["home", "ask", "gov", "health", "docs", "everyday", "aac", "alerts", "sources", "access", "myspace", "eeg"]);

  const state = {
    authMode: "login",
    user: null,
    isGuest: false,
    route: "home",
    loading: false,
    status: null, dbHealth: null, androidRelease: null,
    prefs: {
      experience_theme: "everyday_life", language: "en", appearance: "light",
      surface_mode: "adaptive_glass", font_scale: 1.0, reduced_motion: false,
      reduced_transparency: false, simple_language: false, card_density: "comfortable",
      quiet_hours_start: "", quiet_hours_end: "", notifications_enabled: true,
      haptics_enabled: false, store_conversations: true,
    },
    profile: {}, summary: null,
    journeys: [], journeyFilter: "", govServices: [], govSearch: "",
    documents: [], docSearch: "", docCat: "", docReadiness: null, docMeta: {},
    reminders: [], notifications: [], unread: 0, showArchived: false, notifCat: "all",
    sessions: [], activeSessionId: null, messages: [], lastAi: null, draftTranscript: "",
    sources: [], srcSearch: "",
    healthTab: "medications", healthItems: [], allergyResult: null,
    everydayTab: "bills", everydayItems: [],
    aacPhrases: [], consents: [], devices: [],
    scrollPositions: {},
    recentRoutes: [],
    syncError: "",
  };

  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  const t = (k) => (I18N[state.prefs.language] || I18N.en)[k] || I18N.en[k] || k;

  function toast(msg, kind = "") {
    const el = $("toast");
    el.textContent = msg;
    el.className = "toast" + (kind ? ` ${kind}` : "");
    el.style.display = "block";
    clearTimeout(window._csToast);
    window._csToast = setTimeout(() => { el.style.display = "none"; }, 3200);
  }

  function openModal(title, html, onMount) {
    window._csLastFocus = document.activeElement;
    $("modalTitle").textContent = title;
    $("modalBody").innerHTML = html;
    $("modalBackdrop").classList.add("open");
    if (typeof onMount === "function") onMount($("modalBody"));
    const first = $("modalBody").querySelector("button, input, select, textarea, a");
    if (first) first.focus();
  }
  function closeModal() {
    $("modalBackdrop").classList.remove("open");
    if (window._csLastFocus && typeof window._csLastFocus.focus === "function") {
      try { window._csLastFocus.focus(); } catch {}
    }
    window._csLastFocus = null;
  }

  function openInspector(eyebrow, title, bodyHtml, onMount) {
    if (!$("inspectorBackdrop")) return;
    window._csInspectorFocus = document.activeElement;
    $("inspectorEyebrow").textContent = eyebrow || "Detail Inspector";
    $("inspectorTitle").textContent = title || "Details";
    $("inspectorBody").innerHTML = bodyHtml;
    $("inspectorBackdrop").classList.add("open");
    if (typeof onMount === "function") onMount($("inspectorBody"));
    const closeBtn = $("inspectorCloseBtn");
    if (closeBtn) closeBtn.focus();
  }
  function closeInspector() {
    if (!$("inspectorBackdrop")) return;
    $("inspectorBackdrop").classList.remove("open");
    if (window._csInspectorFocus && typeof window._csInspectorFocus.focus === "function") {
      try { window._csInspectorFocus.focus(); } catch {}
    }
    window._csInspectorFocus = null;
  }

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
    const lv = $("landingView");
    if (lv) {
      lv.classList.toggle("visible", name === "landing");
      lv.style.display = name === "landing" ? "flex" : "none";
    }
    $("authView").style.display = name === "auth" ? "flex" : "none";
    const app = $("mainApp");
    app.classList.toggle("visible", name === "app");
    app.style.display = name === "app" ? "" : "none";
    const fab = $("csFab");
    if (fab) fab.style.display = name === "app" ? "flex" : "none";
    if (name === "landing" && M) {
      M.observeReveals(lv);
      M.bindInteractiveCards(lv);
      M.bindScrollEffects();
    }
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
      setSplash(22, "Checking API readiness…");
      await API.healthz();
      setSplash(48, "Inspecting database dialect & providers…");
      const [st, dbh, rel] = await Promise.all([API.status(), API.dbHealth(), API.androidRelease()]);
      state.status = st; state.dbHealth = dbh; state.androidRelease = rel;
      if ($("authEnvChip")) $("authEnvChip").textContent = `${dbh.dialect.toUpperCase()} • ${st.ai_status}`;
      setSplash(78, "Restoring authenticated session…");
      try {
        const me = await API.me();
        state.user = me.user; state.isGuest = false;
        setSplash(100, "Welcome back.");
        await loadAllData();
        showView("app"); render();
        return;
      } catch (_) {
        try {
          const ref = await API.refresh();
          if (ref && ref.user) {
            state.user = ref.user; state.isGuest = false;
            if (ref.session && ref.session.access_token) API.setAccessToken(ref.session.access_token);
            await loadAllData();
            showView("app"); render();
            return;
          }
        } catch (__) { /* unauthenticated */ }
      }
      // Support deep-link directly into restricted Guest Demo preview (e.g. #guest/home?theme=kids_play)
      const h = (window.location.hash || "").replace(/^#/, "");
      if (h.startsWith("guest/")) {
        const [pathPart, qsPart] = h.split("?");
        const routePart = pathPart.slice("guest/".length) || "home";
        API.setAccessToken(null); state.user = null; state.isGuest = true;
        await loadAllData();
        if (qsPart) {
          const qp = new URLSearchParams(qsPart);
          if (qp.get("theme")) state.prefs.experience_theme = qp.get("theme");
          if (qp.get("dark") === "1") state.prefs.appearance = "dark";
        }
        state.route = MAJOR_BURN_ROUTES.has(routePart) ? routePart : "home";
        showView("app"); render();
        return;
      }
      setSplash(100, "Ready.");
      setTimeout(() => showView("landing"), 180);
    } catch (e) {
      setSplash(100, "Backend unavailable: " + e.message);
      if ($("authEnvChip")) $("authEnvChip").textContent = "Backend unreachable";
    }
  }

  async function loadAllData() {
    state.loading = true;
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
      state.docMeta = { ocr_status: docs.ocr_status, upload_storage_status: docs.upload_storage_status };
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
      state.syncError = "";
    } catch (e) {
      state.syncError = e.message || "Unable to reach backend.";
      toast(state.syncError, "err");
    } finally {
      state.loading = false;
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
    } catch (e) { toast(e.message, "err"); }
  }

  function navigate(route, opts = {}) {
    if (route === state.route && !opts.force) {
      $("mobileDrawer").classList.remove("open");
      return;
    }
    state.scrollPositions[state.route] = window.scrollY || 0;
    $("mobileDrawer").classList.remove("open");
    const useBurn = MAJOR_BURN_ROUTES.has(route) && !opts.instant;
    const swap = () => {
      if (state.route && state.route !== route) {
        state.recentRoutes = [state.route, ...state.recentRoutes.filter((r) => r !== state.route && r !== route)].slice(0, 4);
      }
      state.route = route;
      render();
      window.scrollTo({ top: state.scrollPositions[route] || 0, behavior: "instant" });
      if ($("mainContent")) $("mainContent").focus({ preventScroll: true });
    };
    if (useBurn && M) M.runPageBurn(swap);
    else swap();
  }

  function openEmergencyModal() {
    // High-clarity, zero cinematic burn
    openModal("Emergency Assistance (User-Initiated)", `
      <div class="stack">
        <div class="notice notice-err">${I.emergency("icon-svg")}<div><strong>Important:</strong> CivicSense never claims an emergency call was placed or responders are on the way automatically.</div></div>
        <p class="muted" style="margin:0;">Tap below only if you intentionally want your device dialer to open India's emergency number <strong>112</strong>.</p>
        ${state.profile.emergency_contact ? `<div class="list-item"><div><strong>Saved Trusted Contact</strong><div class="muted">${esc(state.profile.emergency_contact)}</div></div></div>` : ""}
        <a href="tel:112" class="btn btn-danger btn-block">Open Dialer: Call 112</a>
        <button id="emClose" class="btn btn-block" type="button">I am okay — Close</button>
      </div>
    `, (body) => { body.querySelector("#emClose").onclick = closeModal; });
  }

  function copyTextWithFeedback(text, btn) {
    if (!navigator.clipboard) return toast("Clipboard unavailable in this browser", "err");
    navigator.clipboard.writeText(text).then(() => {
      const prev = btn.textContent;
      btn.textContent = "Copied ✓";
      btn.disabled = true;
      setTimeout(() => { btn.textContent = prev; btn.disabled = false; }, 1400);
    }).catch(() => toast("Could not copy text", "err"));
  }

  function openJourneyWizard(journey) {
    const steps = (journey.steps && journey.steps.length) ? journey.steps : [
      { step_index: 0, prompt: "Review requirements", answer_text: "", status: "pending" },
      { step_index: 1, prompt: "Confirm details", answer_text: "", status: "pending" },
      { step_index: 2, prompt: "Verify documents & final review", answer_text: "", status: "pending" },
    ];
    let cur = Math.min(Math.max(0, steps.findIndex((s) => s.status !== "completed")), steps.length - 1);
    if (cur < 0) cur = steps.length - 1;
    const draft = {};
    steps.forEach((s) => { draft[s.step_index] = s.answer_text || ""; });

    const drawWizard = (body) => {
      const st = steps[cur];
      const isLast = cur === steps.length - 1;
      const pct = Math.round(((cur + 1) / steps.length) * 100);
      body.innerHTML = `
        <div class="stack">
          <div class="wizard-bar">
            ${steps.map((x, idx) => `<div class="wizard-step-pill ${idx === cur ? "active" : x.status === "completed" ? "done" : ""}">Step ${idx + 1}</div>`).join("")}
          </div>
          <div class="bar-track"><div class="bar-fill" style="width:${pct}%"></div></div>
          <div class="notice"><strong>Step ${cur + 1} of ${steps.length}:</strong>&nbsp;${esc(st.prompt)}</div>
          ${isLast ? `<div class="surface-subtle stack-sm"><strong style="font-size:0.86rem;">Review Summary (preserved values)</strong>${steps.slice(0, -1).map((x, i) => `<div class="tiny"><strong>Step ${i + 1}:</strong> ${esc(draft[x.step_index] || "(no note yet)")}</div>`).join("")}</div>` : ""}
          <div>
            <label class="field-label" for="wzAns">${isLast ? "Final confirmation note (required to complete)" : "Step notes / confirmation"}</label>
            <textarea id="wzAns" placeholder="Enter your note or confirmation…">${esc(draft[st.step_index])}</textarea>
            <div id="wzErr" class="tiny" style="color:var(--cs-red);margin-top:4px;display:none;">Please enter at least 3 characters before continuing.</div>
          </div>
          ${isLast ? `<label class="list-item" style="cursor:pointer;"><input type="checkbox" id="wzConfirm" /> <span>I have reviewed all checklist steps and want to mark this draft journey complete.</span></label>` : ""}
          <div class="row-between">
            <button id="wzPrev" class="btn" type="button" ${cur === 0 ? "disabled" : ""}>← Previous</button>
            <button id="wzNext" class="btn btn-primary" type="button">${isLast ? "Confirm & Complete" : "Save & Next Step →"}</button>
          </div>
        </div>
      `;
      body.querySelector("#wzAns").oninput = (e) => { draft[st.step_index] = e.target.value; };
      body.querySelector("#wzPrev").onclick = () => { if (cur > 0) { cur--; drawWizard(body); } };
      body.querySelector("#wzNext").onclick = async (e) => {
        const val = body.querySelector("#wzAns").value.trim();
        const errEl = body.querySelector("#wzErr");
        if (val.length < 3) { errEl.style.display = "block"; body.querySelector("#wzAns").focus(); return; }
        if (isLast && !body.querySelector("#wzConfirm").checked) {
          toast("Please tick the confirmation box before completing.", "err"); return;
        }
        errEl.style.display = "none";
        const btn = e.currentTarget;
        btn.disabled = true;
        try {
          await API.saveJourneyStep(journey.id, { step_index: st.step_index, answer_text: val, status: "completed" });
          st.answer_text = val; st.status = "completed";
          if (isLast) {
            await API.completeJourney(journey.id);
            closeModal();
            toast("Journey completed and saved!", "ok");
            await loadAllData(); render();
          } else {
            cur++;
            toast(`Step ${cur} saved`, "ok");
            drawWizard(body);
          }
        } catch (err) {
          toast(err.message, "err");
          btn.disabled = false;
        }
      };
    };
    openModal(`Guided Flow — ${journey.title}`, `<div id="wzMount"></div>`, drawWizard);
  }

  function openCommandPalette() {
    const recentItems = (state.recentRoutes || [])
      .filter((id) => NAV_ITEMS.some((n) => n.id === id))
      .slice(0, 4)
      .map((id) => {
        const nav = NAV_ITEMS.find((n) => n.id === id);
        return { label: t(nav.id), group: "Recent", icon: nav.icon, run: () => navigate(nav.id) };
      });
    const items = [
      ...recentItems,
      ...NAV_ITEMS.map((n) => ({ label: t(n.id), group: "Navigate", icon: n.icon, run: () => navigate(n.id) })),
      { label: "Switch Theme: Everyday Life", group: "Theme", icon: "check", run: () => savePref({ experience_theme: "everyday_life" }) },
      { label: "Switch Theme: Kids Play & Discover", group: "Theme", icon: "check", run: () => savePref({ experience_theme: "kids_play" }) },
      { label: "Switch Theme: Wonderland", group: "Theme", icon: "check", run: () => savePref({ experience_theme: "wonderland" }) },
      { label: "Toggle Light / Dark Mode", group: "Display", icon: "moon", run: () => savePref({ appearance: state.prefs.appearance === "dark" ? "light" : "dark" }) },
      { label: "Language: English (EN)", group: "Language", icon: "ask", run: () => savePref({ language: "en" }) },
      { label: "Language: हिन्दी (HI)", group: "Language", icon: "ask", run: () => savePref({ language: "hi" }) },
      { label: "Language: ગુજરાતી (GU)", group: "Language", icon: "ask", run: () => savePref({ language: "gu" }) },
      { label: "Preview Page-Burn Effect", group: "Motion", icon: "activity", run: () => { if (M) M.runPageBurn(() => {}); } },
      { label: "Open Emergency Plan (112)", group: "Safety", icon: "emergency", run: () => openEmergencyModal() },
    ];
    openModal("Quick Jump & Actions (Ctrl+K)", `
      <div class="stack">
        <input id="cmdFilter" class="input" role="combobox" aria-expanded="true" aria-controls="cmdList" aria-autocomplete="list" placeholder="Search screens, themes, language, or actions…" autofocus />
        <div id="cmdList" role="listbox" class="stack-sm" style="max-height:340px;overflow-y:auto;"></div>
        <div class="tiny" style="text-align:right;">↑↓ navigate · Enter select · Esc close</div>
      </div>
    `, (body) => {
      const input = body.querySelector("#cmdFilter");
      const listEl = body.querySelector("#cmdList");
      let activeIdx = 0;
      let matches = items;

      const renderList = () => {
        if (!matches.length) {
          listEl.innerHTML = `<div class="empty-state">No matching commands found.</div>`;
          return;
        }
        if (activeIdx >= matches.length) activeIdx = 0;
        if (activeIdx < 0) activeIdx = matches.length - 1;
        listEl.innerHTML = matches.map((it, idx) =>
          `<button type="button" role="option" aria-selected="${idx === activeIdx}" class="list-item ${idx === activeIdx ? "cmd-selected" : ""}" style="width:100%;cursor:pointer;justify-content:space-between;align-items:center;" data-cmd-idx="${idx}"><span class="row">${I[it.icon]("icon-svg")}<strong>${esc(it.label)}</strong></span><span class="pill">${esc(it.group)}</span></button>`
        ).join("");
        listEl.querySelectorAll("[data-cmd-idx]").forEach((b) => {
          b.onclick = () => { closeModal(); matches[Number(b.dataset.cmdIdx)].run(); };
        });
        const sel = listEl.querySelector(".cmd-selected");
        if (sel && sel.scrollIntoView) sel.scrollIntoView({ block: "nearest" });
      };

      const filter = (q) => {
        const ql = q.toLowerCase().trim();
        matches = items.filter((it) => !ql || it.label.toLowerCase().includes(ql) || it.group.toLowerCase().includes(ql));
        activeIdx = 0;
        renderList();
      };

      input.oninput = (e) => filter(e.target.value);
      input.onkeydown = (e) => {
        if (e.key === "ArrowDown") { e.preventDefault(); activeIdx++; renderList(); }
        else if (e.key === "ArrowUp") { e.preventDefault(); activeIdx--; renderList(); }
        else if (e.key === "Enter" && matches[activeIdx]) { e.preventDefault(); closeModal(); matches[activeIdx].run(); }
      };
      filter("");
    });
  }

  function renderNav() {
    const build = () => {
      let lastGrp = "";
      return NAV_ITEMS.map((item) => {
        const hdr = item.group !== lastGrp ? `<div class="nav-group-label">${esc(t(item.group))}</div>` : "";
        lastGrp = item.group;
        const badge = item.badge && state.unread > 0 ? `<span class="nav-badge">${state.unread}</span>` : "";
        return `${hdr}<button type="button" class="nav-item ${state.route === item.id ? "active" : ""}" data-nav="${item.id}" title="${esc(t(item.id))}" ${state.route === item.id ? 'aria-current="page"' : ""}>${I[item.icon]("icon-svg")}<span class="nav-label">${esc(t(item.id))}</span>${badge}</button>`;
      }).join("");
    };
    const html = build();
    $("desktopNav").innerHTML = html;
    $("mobileDrawerNav").innerHTML = html;
    document.querySelectorAll("[data-nav]").forEach((btn) => (btn.onclick = () => navigate(btn.dataset.nav)));

    const bottom = [
      { id: "home", icon: "home", lbl: "Home" },
      { id: "ask", icon: "ask", lbl: "Ask" },
      { id: "gov", icon: "gov", lbl: "Services" },
      { id: "docs", icon: "docs", lbl: "Docs" },
      { id: "myspace", icon: "myspace", lbl: "Space" },
    ];
    $("mobileBottomNav").innerHTML = bottom.map((b) =>
      `<button type="button" class="${state.route === b.id ? "active" : ""}" data-bnav="${b.id}" ${state.route === b.id ? 'aria-current="page"' : ""}>${I[b.icon]("icon-svg")}<span>${b.lbl}</span></button>`
    ).join("");
    document.querySelectorAll("[data-bnav]").forEach((b) => (b.onclick = () => navigate(b.dataset.bnav)));

    const dbLabel = state.status ? `${state.status.db_dialect.toUpperCase()} • ${state.status.ai_status}` : "";
    $("sidebarMeta").textContent = `${state.isGuest ? "Guest Preview" : (state.user ? state.user.email : "Account")}\n${dbLabel}`;
  }

  function readinessDonut(pct) {
    const c = Math.max(0, Math.min(100, Number(pct) || 0));
    const r = 40, circ = 2 * Math.PI * r, off = circ * (1 - c / 100);
    return `<svg width="104" height="104" viewBox="0 0 104 104" role="img" aria-label="Document readiness ${c}%">
      <circle cx="52" cy="52" r="${r}" fill="none" stroke="var(--surface-3)" stroke-width="11"/>
      <circle cx="52" cy="52" r="${r}" fill="none" stroke="var(--accent)" stroke-width="11" stroke-linecap="round"
        stroke-dasharray="${circ.toFixed(1)}" stroke-dashoffset="${off.toFixed(1)}" transform="rotate(-90 52 52)"/>
      <text x="52" y="57" text-anchor="middle" fill="var(--text-1)" font-size="18" font-weight="800">${c}%</text>
    </svg>`;
  }

  function renderHome() {
    const s = state.summary || { journeys: { pending: 0, completed: 0, recent: [] }, documents: { total: 0, required: 0, added: 0, missing: 0, expiring_soon: 0, readiness_percent: 0 }, reminders: { pending: 0, completed: 0, upcoming: [] }, notifications: { unread: 0 }, data_origin: "UNKNOWN" };
    const name = state.isGuest ? "Guest" : (state.profile.display_name || (state.user && state.user.display_name) || "Citizen");
    const themeObj = THEME_META.find((m) => m.id === state.prefs.experience_theme) || THEME_META[1];
    const rel = state.androidRelease;
    return `
      <section class="editorial-hero reveal">
        <div class="stack">
          <div class="row">
            <span class="pill" style="background:rgba(255,207,67,0.22);color:#FFF4C2;border-color:rgba(255,207,67,0.42);">${esc(themeObj.name)}</span>
            <span class="pill" style="background:rgba(255,255,255,0.14);color:#FFF;border-color:rgba(255,255,255,0.24);">${esc(state.isGuest ? "Guest Demo Scope" : "Private Account")}</span>
          </div>
          <h2>Good to see you, ${esc(name)}.</h2>
          <p>${esc(state.prefs.simple_language ? "Tap a large card below for clear, one-step help." : t("tagline"))}</p>
          <div class="row">
            <button class="btn btn-yellow magnetic" type="button" data-go="ask">${I.ask("icon-sm")}Ask AI Assistant</button>
            <button class="btn" type="button" data-go="gov" style="background:rgba(255,255,255,0.14);color:#FFF;border-color:rgba(255,255,255,0.34);">Explore Services</button>
            <button class="btn" type="button" data-go="access" style="background:transparent;color:#FFF;border-color:rgba(255,255,255,0.34);">Accessibility</button>
          </div>
        </div>
        <div class="hero-art-wrap parallax-layer">
          <img src="/static/civic-community-illustration.webp" alt="CivicSense inclusive community illustration" />
          <div class="hero-float-badge">
            <span>Doc Readiness: ${s.documents.readiness_percent}%</span>
            <span>${s.notifications.unread} unread</span>
          </div>
        </div>
      </section>

      <section class="reveal reveal-d1" aria-label="Quick actions">
        <div class="row-between" style="margin-bottom:8px;">
          <span class="section-eyebrow">Quick Launch</span>
          <span class="tiny">Scroll horizontally or tap</span>
        </div>
        <div class="snap-carousel">
          <button class="snap-card tilt-card" type="button" data-go="gov"><div class="icon-tile">${I.gov()}</div><strong>Government Prep</strong><span class="tiny">Guided checklists & journeys</span></button>
          <button class="snap-card tilt-card" type="button" data-go="health"><div class="icon-tile">${I.health()}</div><strong>Allergy Preflight</strong><span class="tiny">Label text-match safety check</span></button>
          <button class="snap-card tilt-card" type="button" data-go="docs"><div class="icon-tile">${I.docs()}</div><strong>Document Vault</strong><span class="tiny">Expiry tracking & readiness</span></button>
          <button class="snap-card tilt-card" type="button" data-go="aac"><div class="icon-tile">${I.aac()}</div><strong>AAC Phrase Board</strong><span class="tiny">Large multilingual speech tiles</span></button>
          <button class="snap-card tilt-card" type="button" data-go="sources"><div class="icon-tile">${I.shield()}</div><strong>EvidenceLock</strong><span class="tiny">Inspect grounded demo sources</span></button>
          <button class="snap-card tilt-card" type="button" data-go="myspace"><div class="icon-tile">${I.download()}</div><strong>Android App</strong><span class="tiny">Native Qt 6.12 arm64 APK</span></button>
        </div>
      </section>

      <section class="kpi-strip reveal reveal-d2" aria-label="Live summary metrics">
        <button type="button" class="kpi-cell" data-go="gov"><span class="kpi-label"><span>Active Journeys</span><span class="data-id">01</span></span><span class="kpi-num" data-count-to="${s.journeys.pending}">${s.journeys.pending}</span><span class="tiny">${s.journeys.completed} completed</span></button>
        <button type="button" class="kpi-cell" data-go="docs"><span class="kpi-label"><span>Doc Readiness</span><span class="data-id">02</span></span><span class="kpi-num" data-count-to="${s.documents.readiness_percent}" data-suffix="%">${s.documents.readiness_percent}%</span><div class="bar-track" style="margin-top:2px;"><div class="bar-fill" style="width:${s.documents.readiness_percent}%;"></div></div></button>
        <button type="button" class="kpi-cell" data-go="alerts"><span class="kpi-label"><span>Pending Reminders</span><span class="data-id">03</span></span><span class="kpi-num" data-count-to="${s.reminders.pending}">${s.reminders.pending}</span><span class="tiny">${s.reminders.completed} completed</span></button>
        <button type="button" class="kpi-cell" data-go="alerts"><span class="kpi-label"><span>Unread Alerts</span><span class="data-id">04</span></span><span class="kpi-num" data-count-to="${s.notifications.unread}">${s.notifications.unread}</span><span class="tiny">In-app CivicPulse</span></button>
      </section>

      <section class="bento-asymmetric reveal reveal-d3">
        <div class="surface stack">
          <div class="row-between">
            <div><span class="section-eyebrow">DocSense</span><h3 class="section-title">Readiness Breakdown</h3></div>
            <button class="btn btn-sm" type="button" data-go="docs">Manage Docs</button>
          </div>
          <div class="donut-wrap">
            ${readinessDonut(s.documents.readiness_percent)}
            <div class="stack-sm" style="flex:1;min-width:190px;">
              <div class="row-between"><span class="muted">Required Added</span><strong>${s.documents.added}</strong></div>
              <div class="row-between"><span class="muted">Missing / Required</span><strong>${s.documents.missing}</strong></div>
              <div class="row-between"><span class="muted">Expiring (30d)</span><strong>${s.documents.expiring_soon}</strong></div>
              <div class="tiny" style="padding-top:4px;border-top:1px solid var(--border-1);">Live origin: ${esc(s.data_origin)}</div>
            </div>
          </div>
        </div>

        <div class="surface stack">
          <div class="row-between">
            <div><span class="section-eyebrow">Provider</span><h3 class="section-title">Runtime Status</h3></div>
            <span class="pill pill-teal">${esc(state.status ? state.status.ai_status : "Demo Mode")}</span>
          </div>
          <div class="stack-sm">
            <div class="row-between"><span class="muted">Database</span><strong>${esc(state.status ? state.status.db_dialect.toUpperCase() : "—")}</strong></div>
            <div class="row-between"><span class="muted">Notifications</span><strong>In-app only</strong></div>
            <div class="row-between"><span class="muted">Cinematic Motion</span><strong style="text-transform:capitalize;">${esc(M.getMode())}</strong></div>
          </div>
          <div style="margin-top:auto;">
            ${rel && rel.available ? `<a class="btn btn-primary btn-sm btn-block" href="${esc(rel.download_url)}" target="_blank" rel="noopener">${I.download("icon-sm")}Download Android APK</a>` : `<button class="btn btn-sm btn-block" type="button" data-go="myspace">${I.download("icon-sm")}Android APK Status</button>`}
          </div>
        </div>
      </section>

      <section class="grid-2 reveal">
        <div class="surface stack">
          <div class="row-between">
            <div><span class="section-eyebrow">Need2Path</span><h3 class="section-title">Recent Journeys</h3></div>
            <button class="btn btn-sm" type="button" data-go="gov">Open All</button>
          </div>
          ${(s.journeys.recent || []).length
            ? `<div class="timeline">${s.journeys.recent.map((j) => `<div class="timeline-node ${j.status === "completed" ? "done" : ""}"><div class="row-between"><div><strong>${esc(j.title)}</strong><div class="tiny">${esc(j.sector)} • ${esc(j.status)} • step ${j.current_step}</div></div><button class="btn btn-sm" type="button" data-go="gov">Resume</button></div></div>`).join("")}</div>`
            : `<div class="empty-state">No active journeys yet. Start one in Government Services.</div>`}
        </div>

        <div class="surface stack">
          <div class="row-between">
            <div><span class="section-eyebrow">CivicPulse</span><h3 class="section-title">Upcoming Reminders</h3></div>
            <button class="btn btn-sm" type="button" data-go="alerts">Open Inbox</button>
          </div>
          ${(s.reminders.upcoming || []).length
            ? s.reminders.upcoming.map((r) => `<div class="list-item"><div><strong>${esc(r.title)}</strong><div class="tiny">${esc(r.category)} • Due ${esc(r.due_at)}</div></div><button class="btn btn-sm btn-accent" type="button" data-rdone="${esc(r.id)}">Done</button></div>`).join("")
            : `<div class="empty-state">All clear — no pending reminders scheduled.</div>`}
        </div>
      </section>
    `;
  }

  function renderAsk() {
    const aiState = state.status ? state.status.ai_status : "Demo Mode";
    const browserSpeech = Boolean(window.SpeechRecognition || window.webkitSpeechRecognition);
    const prompts = ["Prepare an income certificate checklist", "Medication reminder safety guidance", "Check allergy label instructions", "Track my monthly electricity bill"];
    return `
      <div class="notice ${aiState === "Connected" ? "notice-ok" : "notice-warn"} reveal">
        ${I.info("icon-svg")}
        <div><strong>BhashaBridge AI Status:</strong> Running in <strong>${esc(aiState)}</strong>${aiState !== "Connected" ? " (no Gemini API key configured — deterministic grounded responses active)." : "."} Browser mic: <strong>${browserSpeech ? "Available" : "Unsupported"}</strong>.</div>
      </div>
      <div class="chat-split reveal reveal-d1">
        <aside class="surface stack" style="align-self:start;">
          <div class="row-between"><h3 class="section-title">History (${state.sessions.length})</h3><button id="askNewBtn" class="btn btn-sm btn-primary" type="button">${I.plus("icon-sm")}New</button></div>
          <label class="tiny" style="display:flex;align-items:center;gap:7px;cursor:pointer;">
            <input type="checkbox" id="storeConvChk" ${state.prefs.store_conversations ? "checked" : ""} /> Save conversation history
          </label>
          <div class="stack-sm" style="max-height:360px;overflow-y:auto;">
            ${state.sessions.length ? state.sessions.map((s) => `<div class="list-item" style="padding:10px;"><div><strong style="font-size:0.8rem;">${esc(s.id)}</strong><div class="tiny">${esc(s.language.toUpperCase())} • ${esc(s.updated_at.slice(5, 16).replace("T", " "))}</div></div><div class="row"><button class="btn btn-sm" type="button" data-open-ses="${esc(s.id)}">Open</button><button class="btn btn-sm btn-danger" type="button" data-del-ses="${esc(s.id)}">✕</button></div></div>`).join("") : `<div class="empty-state" style="padding:18px 10px;">No saved sessions.</div>`}
          </div>
        </aside>

        <section class="surface stack">
          <div class="row-between">
            <div><span class="section-eyebrow">BhashaBridge</span><h2 class="section-title">Multilingual Assistant (${esc(state.prefs.language.toUpperCase())})</h2></div>
            <span class="pill pill-teal">${esc(aiState)}</span>
          </div>
          <div class="row">${prompts.map((p) => `<button type="button" class="prompt-chip" data-prompt="${esc(p)}">${esc(p)}</button>`).join("")}</div>
          <div class="chat-log" id="chatLog" aria-live="polite">
            ${state.messages.length
              ? state.messages.map((m) => `<div class="chat-msg ${m.role === "user" ? "chat-user" : "chat-bot"}"><div class="tiny" style="opacity:0.75;margin-bottom:3px;color:inherit;">${m.role === "user" ? "You" : "CivicSense"}</div>${esc(m.content)}${m.provider_status ? `<div class="tiny" style="margin-top:5px;">${esc(m.provider_status)}</div>` : ""}</div>`).join("")
              : `<div class="empty-state">Ask a question in English, हिन्दी, or ગુજરાતી — or tap a suggestion above.</div>`}
          </div>
          <div>
            <label class="field-label" for="askInput">Message (editable transcript)</label>
            <textarea id="askInput" placeholder="Type your question…">${esc(state.draftTranscript)}</textarea>
          </div>
          <div class="row">
            <button id="askSendBtn" class="btn btn-primary magnetic" type="button">${I.send("icon-sm")}Send</button>
            <button id="askVoiceBtn" class="btn" type="button" ${browserSpeech ? "" : "disabled"}>${I.mic("icon-sm")}${browserSpeech ? "Voice Input" : "Mic Unavailable"}</button>
          </div>
          ${state.lastAi ? `<div class="surface-subtle stack-sm">
            <div class="row-between"><strong>Grounded Guidance</strong><span class="pill pill-teal">${esc(state.lastAi.provider_name)}</span></div>
            <p class="muted" style="margin:0;">${esc(state.lastAi.explanation)}</p>
            ${state.lastAi.next_question ? `<div class="notice">${esc(state.lastAi.next_question)}</div>` : ""}
            ${(state.lastAi.citations || []).map((c) => `<div class="list-item"><div><strong>${esc(c.source_id)} — ${esc(c.title)}</strong><div class="tiny">${esc(c.issuer)} • Checked ${esc(c.last_checked)} • ${esc(c.freshness)}</div><div class="muted">${esc(c.excerpt)}</div></div></div>`).join("")}
            <div class="tiny">Safety: ${esc(state.lastAi.safety_note)}</div>
          </div>` : ""}
        </section>
      </div>
    `;
  }

  function renderGov() {
    const q = state.govSearch.toLowerCase();
    const svcs = state.govServices.filter((s) => !q || s.title.toLowerCase().includes(q) || s.category.toLowerCase().includes(q) || s.summary.toLowerCase().includes(q));
    const journeys = state.journeys.filter((j) => !state.journeyFilter || j.status === state.journeyFilter);
    return `
      <div class="notice notice-warn reveal">${I.info("icon-svg")}<div><strong>SERVICE PACK CONFIGURATION REQUIRED (DEMO):</strong> Pathways are illustrative preparation guides only — never official eligibility determinations or government submissions.</div></div>
      <section class="surface stack reveal reveal-d1">
        <div class="row-between">
          <div><span class="section-eyebrow">Service Guides</span><h2 class="section-title">Preparation Pathways</h2></div>
          <input id="govSearchInput" class="input" style="max-width:280px;min-height:40px;" placeholder="Search services…" value="${esc(state.govSearch)}" />
        </div>
        <div class="grid-3">
          ${svcs.map((s) => `<div class="list-item tilt-card" style="flex-direction:column;height:100%;">
            <div class="row-between" style="width:100%;"><span class="pill pill-blue">${esc(s.category)}</span><span class="pill pill-warn">${esc(s.status)}</span></div>
            <strong style="margin-top:4px;">${esc(s.title)}</strong>
            <p class="tiny" style="margin:0;">${esc(s.summary)}</p>
            <div class="tiny" style="margin-top:auto;"><strong>Docs:</strong> ${esc((s.required_docs || []).join(", "))}</div>
            <button class="btn btn-primary btn-sm btn-block" type="button" data-start-svc="${esc(s.id)}">Start Journey</button>
          </div>`).join("")}
        </div>
      </section>

      <section class="surface stack reveal reveal-d2">
        <div class="row-between">
          <div><span class="section-eyebrow">Need2Path</span><h2 class="section-title">Your Saved Journeys (${journeys.length})</h2></div>
          <div class="row">
            <select id="jFilter" class="input" style="width:auto;min-height:38px;">
              <option value="">All statuses</option>
              <option value="in_progress" ${state.journeyFilter === "in_progress" ? "selected" : ""}>In Progress</option>
              <option value="paused" ${state.journeyFilter === "paused" ? "selected" : ""}>Paused</option>
              <option value="completed" ${state.journeyFilter === "completed" ? "selected" : ""}>Completed</option>
              <option value="cancelled" ${state.journeyFilter === "cancelled" ? "selected" : ""}>Cancelled</option>
            </select>
            <button id="newJourneyBtn" class="btn btn-accent btn-sm" type="button">${I.plus("icon-sm")}Custom</button>
          </div>
        </div>
        ${journeys.length ? journeys.map((j) => {
          const steps = j.steps || [];
          const done = steps.filter((st) => st.status === "completed").length;
          const pct = steps.length ? Math.round((done / steps.length) * 100) : 0;
          return `<div class="list-item" style="flex-direction:column;width:100%;">
            <div class="row-between" style="width:100%;">
              <div><strong>${esc(j.title)}</strong><div class="tiny">${esc(j.sector)} • ${done}/${steps.length} steps (${pct}%)</div></div>
              <span class="pill ${j.status === "completed" ? "pill-teal" : j.status === "cancelled" ? "pill-red" : "pill-blue"}">${esc(j.status)}</span>
            </div>
            <div class="bar-track" style="width:100%;"><div class="bar-fill" style="width:${pct}%"></div></div>
            <div class="timeline" style="width:100%;">
              ${steps.map((st) => `<div class="timeline-node ${st.status === "completed" ? "done" : ""}"><div class="row-between"><div><strong style="font-size:0.86rem;">${esc(st.prompt)}</strong>${st.answer_text ? `<div class="tiny">${esc(st.answer_text)}</div>` : ""}</div><button class="btn btn-sm" type="button" data-jstep="${esc(j.id)}|${st.step_index}|${esc(st.prompt)}|${esc(st.answer_text)}">${st.status === "completed" ? "Edit" : "Save"}</button></div></div>`).join("")}
            </div>
            <div class="row">
              <button class="btn btn-sm btn-primary" type="button" data-jwiz="${esc(j.id)}">Open Guided Wizard</button>
              ${j.status === "in_progress" ? `<button class="btn btn-sm" type="button" data-jact="pause|${esc(j.id)}">Pause</button>` : ""}
              ${j.status === "paused" ? `<button class="btn btn-sm" type="button" data-jact="resume|${esc(j.id)}">Resume</button>` : ""}
              ${j.status !== "completed" && j.status !== "cancelled" ? `<button class="btn btn-sm btn-accent" type="button" data-jact="complete|${esc(j.id)}">Complete</button><button class="btn btn-sm" type="button" data-jact="cancel|${esc(j.id)}">Cancel</button>` : ""}
              <button class="btn btn-sm btn-danger" type="button" data-jact="delete|${esc(j.id)}">Delete</button>
            </div>
          </div>`;
        }).join("") : `<div class="empty-state">No journeys yet. Pick a guide above to track progress step by step.</div>`}
      </section>
    `;
  }

  function renderHealth() {
    const labelMap = { medications: "Medications", appointments: "Appointments", allergies: "Saved Allergies" };
    return `
      <div class="notice notice-ok reveal">${I.health("icon-svg")}<div><strong>Calm Care Coordination (Non-Diagnostic):</strong> Records are user-entered only. Not connected to Apple Health or Health Connect. Never diagnoses conditions or adjusts doses.</div></div>
      <div class="bento-asymmetric reveal reveal-d1">
        <section class="surface stack">
          <div class="row-between">
            <div><span class="section-eyebrow">Records</span><h2 class="section-title">${esc(labelMap[state.healthTab])}</h2></div>
            <button class="btn btn-danger btn-sm" type="button" data-action="emergency">Emergency (112)</button>
          </div>
          <div class="tab-bar">${Object.entries(labelMap).map(([k, v]) => `<button type="button" class="btn btn-sm ${state.healthTab === k ? "btn-active" : ""}" data-htab="${k}">${v}</button>`).join("")}</div>
          <form id="healthAddForm" class="grid-3">
            <input id="hName" class="input" placeholder="${state.healthTab === "medications" ? "Medicine label" : state.healthTab === "appointments" ? "Clinic / Doctor" : "Allergen (e.g. peanut)"}" required />
            <input id="hDetail" class="input" placeholder="${state.healthTab === "medications" ? "Clinician schedule" : state.healthTab === "appointments" ? "Date & time" : "Severity note"}" />
            <button class="btn btn-primary" type="submit">Add Record</button>
          </form>
          ${state.healthItems.length ? state.healthItems.map((it) => `<div class="list-item"><div><strong>${esc(it.name || it.title || "Record")}</strong><div class="tiny">${esc(it.detail || "")}</div></div><button class="btn btn-sm btn-danger" type="button" data-hdel="${esc(it.id)}">Delete</button></div>`).join("") : `<div class="empty-state">No ${esc(labelMap[state.healthTab].toLowerCase())} recorded yet.</div>`}
        </section>

        <section class="surface stack">
          <div><span class="section-eyebrow">Safety Preflight</span><h3 class="section-title">Allergy Text-Match Check</h3></div>
          <form id="allergyForm" class="stack-sm">
            <textarea id="algIngredients" placeholder="Paste exact package ingredient text…" required></textarea>
            <input id="algList" class="input" value="peanut, milk, gluten" aria-label="Declared allergens" />
            <button class="btn btn-accent btn-block" type="submit">Check Label Text</button>
          </form>
          ${state.allergyResult ? `<div class="notice ${state.allergyResult.verdict === "Declared allergen found" ? "notice-err" : state.allergyResult.verdict === "No match visible" ? "notice-ok" : "notice-warn"}"><div><strong>${esc(state.allergyResult.verdict)}</strong>${(state.allergyResult.matched_allergens || []).length ? ` — ${esc(state.allergyResult.matched_allergens.join(", "))}` : ""}<div class="tiny" style="margin-top:4px;">${esc(state.allergyResult.disclaimer)}</div></div></div>` : ""}
        </section>
      </div>
    `;
  }

  function renderDocs() {
    const r = state.docReadiness || { total_required: 0, added_count: 0, missing_count: 0, expired_count: 0, needs_review_count: 0, note: "" };
    const pct = r.total_required ? Math.round((r.added_count / r.total_required) * 100) : 0;
    const today = new Date().toISOString().slice(0, 10);
    return `
      <div class="notice notice-warn reveal">${I.info("icon-svg")}<div><strong>DocSense OCR & Storage:</strong> OCR is <strong>${esc(state.docMeta.ocr_status === "configured" ? "Active" : "Not Active (Demo)")}</strong>. Binary file uploads require external object storage — metadata tracking only.</div></div>
      <section class="bento-asymmetric reveal reveal-d1">
        <div class="surface stack">
          <div class="row-between">
            <div><span class="section-eyebrow">DocSense Workspace</span><h2 class="section-title">Document Checklist</h2></div>
            <button id="addDocBtn" class="btn btn-primary btn-sm" type="button">${I.plus("icon-sm")}Add Document</button>
          </div>
          <div class="row">
            <input id="docSearchInput" class="input" style="flex:1;min-width:170px;min-height:40px;" placeholder="Search documents…" value="${esc(state.docSearch)}" />
            <select id="docCatFilter" class="input" style="width:auto;min-height:40px;">
              <option value="">All categories</option>
              ${["General", "Identity", "Address", "Income", "Health", "Education", "Finance"].map((c) => `<option value="${c}" ${state.docCat === c ? "selected" : ""}>${c}</option>`).join("")}
            </select>
            <button id="docFilterBtn" class="btn btn-sm" type="button">Filter</button>
          </div>
          ${state.documents.length ? `<div class="data-table">${state.documents.map((d) => {
            const isExp = d.expiry_date && d.expiry_date < today;
            const cls = d.status === "Added" ? "pill-teal" : d.status === "Expired" || isExp ? "pill-red" : "pill-warn";
            return `<div class="data-row" data-dinspect="${esc(d.id)}" role="button" tabindex="0"><div class="stack-sm" style="gap:3px;min-width:0;"><div class="row" style="gap:7px;"><span class="data-title">${esc(d.title)}</span><span class="pill ${cls}">${esc(d.status)}</span></div><div class="row data-meta" style="gap:8px;"><span>${esc(d.category)}</span><span>·</span><span>${d.required ? "Required" : "Optional"}</span>${d.expiry_date ? `<span>· Exp ${esc(d.expiry_date)}</span>` : ""}</div></div><div class="row" style="gap:5px;"><button class="btn btn-sm btn-ghost" type="button" data-dedit="${esc(d.id)}">Edit</button><button class="btn btn-sm btn-danger" type="button" data-ddel="${esc(d.id)}">Delete</button></div></div>`;
          }).join("")}</div>` : `<div class="empty-state">No documents yet. Add identity, address, or health records to track readiness.</div>`}
        </div>

        <div class="surface stack" style="align-self:start;">
          <span class="section-eyebrow">Readiness</span>
          <div style="display:flex;justify-content:center;padding:6px 0;">${readinessDonut(pct)}</div>
          <div class="stack-sm">
            <div class="row-between"><span class="muted">Added</span><span class="pill pill-teal">${r.added_count}</span></div>
            <div class="row-between"><span class="muted">Missing / Required</span><span class="pill pill-warn">${r.missing_count}</span></div>
            <div class="row-between"><span class="muted">Expired</span><span class="pill pill-red">${r.expired_count}</span></div>
            <div class="row-between"><span class="muted">Needs Review</span><span class="pill">${r.needs_review_count}</span></div>
          </div>
          <div class="tiny">${esc(r.note)}</div>
        </div>
      </section>
    `;
  }

  function renderEveryday() {
    const labels = { bills: "Bills & Due Dates", tasks: "Daily Tasks", objects: "Find My Object" };
    return `
      <div class="notice reveal">${I.everyday("icon-svg")}<div>Offline personal planning records. CivicSense does not process bill payments or track live GPS beacons.</div></div>
      <section class="surface stack reveal reveal-d1">
        <div class="tab-bar">${Object.entries(labels).map(([k, v]) => `<button type="button" class="btn btn-sm ${state.everydayTab === k ? "btn-active" : ""}" data-etab="${k}">${v}</button>`).join("")}</div>
        <form id="everydayAddForm" class="grid-3">
          <input id="eTitle" class="input" placeholder="${state.everydayTab === "bills" ? "Bill name" : state.everydayTab === "tasks" ? "Task description" : "Object name (e.g. Keys)"}" required />
          <input id="eDetail" class="input" placeholder="${state.everydayTab === "bills" ? "Amount / due date" : state.everydayTab === "tasks" ? "Priority / time" : "Last seen note"}" />
          <button class="btn btn-primary" type="submit">Add Item</button>
        </form>
        ${state.everydayItems.length ? state.everydayItems.map((it) => `<div class="list-item"><div><strong>${esc(it.name || it.title || "Item")}</strong><div class="tiny">${esc(it.detail || "")}</div></div><button class="btn btn-sm btn-danger" type="button" data-edel="${esc(it.id)}">Delete</button></div>`).join("") : `<div class="empty-state">No ${esc(labels[state.everydayTab].toLowerCase())} saved yet.</div>`}
      </section>
    `;
  }

  function renderAac() {
    const ttsReady = typeof window.speechSynthesis !== "undefined";
    const lang = state.prefs.language || "en";
    return `
      <div class="notice ${ttsReady ? "notice-ok" : "notice-warn"} reveal">${I.aac("icon-svg")}<div><strong>AAC Speech Output:</strong> Browser text-to-speech is <strong>${ttsReady ? "Available" : "Unavailable"}</strong>. Every tile opens a large spotlight requiring explicit confirmation before speaking.</div></div>
      <section class="surface stack reveal reveal-d1">
        <div><span class="section-eyebrow">AccessCore AAC</span><h2 class="section-title">Quick Phrase Board (${esc(lang.toUpperCase())})</h2></div>
        <div class="aac-grid">
          ${state.aacPhrases.map((p) => {
            const text = p[lang] || p.en;
            return `<button type="button" class="aac-tile tilt-card" data-aac="${esc(text)}"><span>${esc(text)}</span><span class="tiny">${esc(lang !== "en" ? p.en : "Tap to enlarge & speak")}</span></button>`;
          }).join("")}
        </div>
      </section>
    `;
  }

  function renderAlerts() {
    const filtered = state.notifications.filter((n) => {
      if (state.notifCat === "all") return true;
      if (state.notifCat === "unread") return !n.is_read;
      return (n.category || "general").toLowerCase() === state.notifCat;
    });
    const unreadItems = filtered.filter((n) => !n.is_read);
    const readItems = filtered.filter((n) => n.is_read);
    const renderNotifRow = (n) => `<div class="list-item" style="${n.is_read ? "opacity:0.78;" : "box-shadow:inset 4px 0 0 var(--accent);"}"><div><strong>${esc(n.title)}</strong><div class="muted">${esc(n.body)}</div><div class="tiny">${esc(n.category)} • ${esc(n.delivery_state)}</div></div><div class="row">${!n.is_read ? `<button class="btn btn-sm" type="button" data-nread="${esc(n.id)}">Read</button>` : ""}${!n.archived ? `<button class="btn btn-sm" type="button" data-narch="${esc(n.id)}">Archive</button>` : ""}<button class="btn btn-sm btn-danger" type="button" data-ndel="${esc(n.id)}">✕</button></div></div>`;
    return `
      <div class="notice reveal">${I.alerts("icon-svg")}<div><strong>CivicPulse Delivery:</strong> Persistent <strong>in-app notifications</strong> only. OS push notifications are not configured on this deployment.</div></div>
      <div class="bento-asymmetric reveal reveal-d1">
        <section class="surface stack">
          <div class="row-between">
            <div><span class="section-eyebrow">Inbox</span><h2 class="section-title">Notifications (${state.unread} unread)</h2></div>
            <div class="row">
              <label class="tiny" style="display:flex;align-items:center;gap:5px;"><input type="checkbox" id="showArchChk" ${state.showArchived ? "checked" : ""} /> Archived</label>
              <button id="readAllBtn" class="btn btn-sm" type="button">Mark all read</button>
            </div>
          </div>
          <div class="tab-bar">${["all", "unread", "reminders", "journeys", "system"].map((c) => `<button type="button" class="btn btn-sm ${state.notifCat === c ? "btn-active" : ""}" data-ncat="${c}" style="text-transform:capitalize;">${c}</button>`).join("")}</div>
          ${filtered.length ? `
            ${unreadItems.length ? `<div class="tiny" style="font-weight:800;letter-spacing:0.06em;text-transform:uppercase;">Unread (${unreadItems.length})</div>${unreadItems.map(renderNotifRow).join("")}` : ""}
            ${readItems.length ? `<div class="tiny" style="font-weight:800;letter-spacing:0.06em;text-transform:uppercase;margin-top:6px;">Read (${readItems.length})</div>${readItems.map(renderNotifRow).join("")}` : ""}
          ` : `<div class="empty-state">No notifications match this filter.</div>`}
        </section>

        <section class="surface stack">
          <div><span class="section-eyebrow">Schedule</span><h2 class="section-title">Reminders (${state.reminders.length})</h2></div>
          <form id="remForm" class="stack-sm">
            <input id="remTitle" class="input" placeholder="Reminder title" required />
            <input id="remDue" class="input" type="datetime-local" value="2027-01-05T09:00" required />
            <div class="grid-2">
              <select id="remRepeat" class="input"><option value="none">No repeat</option><option value="daily">Daily</option><option value="weekly">Weekly</option><option value="monthly">Monthly</option></select>
              <input id="remCat" class="input" placeholder="Category" value="general" />
            </div>
            <button class="btn btn-primary btn-block" type="submit">Create Reminder</button>
          </form>
          ${state.reminders.map((r) => `<div class="list-item"><div><strong>${esc(r.title)}</strong><div class="tiny">${esc(r.status)} • ${esc(r.repeat_rule)} • ${esc(r.due_at)}</div></div><div class="row">${r.status === "pending" ? `<button class="btn btn-sm btn-accent" type="button" data-rdone="${esc(r.id)}">Done</button>` : ""}<button class="btn btn-sm btn-danger" type="button" data-rdel="${esc(r.id)}">✕</button></div></div>`).join("")}
          <div class="surface-subtle stack-sm">
            <strong style="font-size:0.84rem;">Quiet Hours</strong>
            <div class="grid-2"><input id="qhStart" class="input" type="time" value="${esc(state.prefs.quiet_hours_start || "")}" /><input id="qhEnd" class="input" type="time" value="${esc(state.prefs.quiet_hours_end || "")}" /></div>
            <button id="saveQhBtn" class="btn btn-sm" type="button">Save Quiet Hours</button>
          </div>
        </section>
      </div>
    `;
  }

  function renderSources() {
    return `
      <div class="notice notice-warn reveal">${I.shield("icon-svg")}<div><strong>EvidenceLock Registry (DEMO):</strong> Synthetic demonstration packs — never presented as verified official government approvals or clinical guidance.</div></div>
      <section class="surface stack reveal reveal-d1">
        <div class="row-between">
          <div><span class="section-eyebrow">Trust Registry</span><h2 class="section-title">Approved Sources (${state.sources.length})</h2></div>
          <div class="row"><input id="srcSearch" class="input" style="max-width:250px;min-height:40px;" placeholder="Search sources…" value="${esc(state.srcSearch)}" /><button id="srcSearchBtn" class="btn btn-sm" type="button">Search</button></div>
        </div>
        <div class="grid-2">
          ${state.sources.map((s) => `<div class="list-item tilt-card" style="flex-direction:column;">
            <div class="row-between" style="width:100%;"><span class="pill pill-blue">${esc(s.source_id)}</span><span class="pill pill-warn">${esc(s.freshness)}</span></div>
            <strong>${esc(s.title)}</strong>
            <div class="tiny">${esc(s.issuer)} • v${esc(s.version_date)} • Checked ${esc(s.last_checked)}</div>
            <p class="muted" style="margin:4px 0;">${esc(s.excerpt)}</p>
            <div class="row">
              <button class="btn btn-sm" type="button" data-copy="${esc(s.source_id)}">Copy ID</button>
              <button class="btn btn-sm" type="button" data-src-rep="${esc(s.source_id)}">Report Issue</button>
            </div>
          </div>`).join("")}
        </div>
      </section>
    `;
  }

  function renderAccess() {
    const p = state.prefs;
    const motion = M.getMode();
    return `
      <section class="surface stack reveal">
        <div><span class="section-eyebrow">Experience Identities</span><h2 class="section-title">Choose Your Visual World</h2><p class="muted" style="margin:4px 0 0;">Three distinct design identities sharing the same backend, privacy protections, and data.</p></div>
        <div class="grid-3">
          ${THEME_META.map((m) => `<button type="button" class="theme-gallery-card tilt-card ${p.experience_theme === m.id ? "active" : ""}" data-theme-pick="${m.id}">
            <div class="theme-wireframe" style="background:${m.wf.bg};">
              <div class="wf-bar" style="background:${m.wf.bar};"></div>
              <div class="wf-body">
                <div class="wf-hero" style="background:${m.wf.hero};"></div>
                <div class="wf-row"><div class="wf-card" style="background:${m.wf.card};"></div><div class="wf-card" style="background:${m.wf.card};"></div></div>
              </div>
            </div>
            <div class="row-between" style="width:100%;"><strong>${esc(m.name)}</strong><span style="width:12px;height:12px;border-radius:50%;background:${m.wf.dot};display:inline-block;"></span></div>
            <span class="tiny">${esc(m.desc)}</span>
            <span class="pill ${p.experience_theme === m.id ? "pill-teal" : ""}">${p.experience_theme === m.id ? "Active Theme" : "Apply Theme"}</span>
          </button>`).join("")}
        </div>
      </section>

      <section class="surface stack reveal reveal-d1">
        <div><span class="section-eyebrow">Signature Transitions</span><h2 class="section-title">Cinematic Motion</h2><p class="muted" style="margin:4px 0 0;">Controls the page-burning dissolve transition, ember particles, parallax, and scroll reveals.</p></div>
        <div class="grid-4">
          ${[["full", "Full Experience", "Page-burn + embers + parallax"], ["balanced", "Balanced", "Smooth dissolve, no particles"], ["reduced", "Reduced", "Subtle 180ms fade"], ["off", "Off", "Instant transitions"]].map(([id, lbl, desc]) =>
            `<button type="button" class="list-item" style="flex-direction:column;cursor:pointer;text-align:left;${motion === id ? "border:2px solid var(--accent);background:var(--accent-soft);" : ""}" data-motion-pick="${id}"><strong>${lbl}</strong><span class="tiny">${desc}</span></button>`
          ).join("")}
        </div>
      </section>

      <section class="surface stack reveal reveal-d2">
        <div><span class="section-eyebrow">AccessCore</span><h2 class="section-title">Global Accessibility Controls</h2></div>
        <div class="grid-2">
          <div><label class="field-label" for="accFontScale">Font Scale: <strong id="accFontVal">${Math.round((p.font_scale || 1) * 100)}%</strong></label><input id="accFontScale" type="range" min="0.9" max="1.6" step="0.05" value="${p.font_scale || 1}" style="width:100%;" /></div>
          <div><label class="field-label" for="accLang">Language</label><select id="accLang" class="input"><option value="en" ${p.language === "en" ? "selected" : ""}>English (EN)</option><option value="hi" ${p.language === "hi" ? "selected" : ""}>हिन्दी (Hindi)</option><option value="gu" ${p.language === "gu" ? "selected" : ""}>ગુજરાતી (Gujarati)</option></select></div>
          <div><label class="field-label" for="accAppearance">Appearance</label><select id="accAppearance" class="input"><option value="light" ${p.appearance === "light" ? "selected" : ""}>Light</option><option value="dark" ${p.appearance === "dark" ? "selected" : ""}>Dark</option><option value="system" ${p.appearance === "system" ? "selected" : ""}>Follow System</option></select></div>
          <div><label class="field-label" for="accSurface">Surface Mode</label><select id="accSurface" class="input"><option value="adaptive_glass" ${p.surface_mode === "adaptive_glass" ? "selected" : ""}>Adaptive Glass</option><option value="solid" ${p.surface_mode === "solid" ? "selected" : ""}>Solid</option><option value="high_contrast" ${p.surface_mode === "high_contrast" ? "selected" : ""}>High Contrast (WCAG)</option></select></div>
          <div><label class="field-label" for="accDensity">Card Density</label><select id="accDensity" class="input"><option value="compact" ${p.card_density === "compact" ? "selected" : ""}>Compact</option><option value="comfortable" ${p.card_density === "comfortable" ? "selected" : ""}>Comfortable</option><option value="spacious" ${p.card_density === "spacious" ? "selected" : ""}>Spacious</option></select></div>
        </div>
        <div class="grid-3">
          <label class="list-item" style="cursor:pointer;"><input type="checkbox" id="accMotion" ${p.reduced_motion ? "checked" : ""} /> <span>Reduced Motion</span></label>
          <label class="list-item" style="cursor:pointer;"><input type="checkbox" id="accTransp" ${p.reduced_transparency ? "checked" : ""} /> <span>Reduced Transparency</span></label>
          <label class="list-item" style="cursor:pointer;"><input type="checkbox" id="accSimple" ${p.simple_language ? "checked" : ""} /> <span>Simple-Language Mode</span></label>
        </div>
      </section>
    `;
  }

  function renderMySpace() {
    const rel = state.androidRelease || {};
    const apkHref = rel.available && rel.download_url ? rel.download_url : "https://drive.google.com/uc?export=download&id=10t_RwAx_fxMUqFa6BU93BDVSIZqZbln_";
    return `
      <div class="grid-2 reveal">
        <section class="surface stack">
          <div><span class="section-eyebrow">Profile</span><h2 class="section-title">Account & Emergency Info</h2></div>
          <form id="profileForm" class="stack-sm">
            <div><label class="field-label" for="profName">Display Name</label><input id="profName" class="input" value="${esc(state.profile.display_name || (state.user && state.user.display_name) || "")}" /></div>
            <div><label class="field-label" for="profEmerg">Trusted Emergency Contact</label><input id="profEmerg" class="input" placeholder="Name & phone" value="${esc(state.profile.emergency_contact || "")}" /></div>
            <div><label class="field-label" for="profHosp">Preferred Clinic / Hospital</label><input id="profHosp" class="input" value="${esc(state.profile.preferred_hospital || "")}" /></div>
            <button class="btn btn-primary" type="submit">Save Profile</button>
          </form>
        </section>

        <section class="surface stack tilt-card">
          <div><span class="section-eyebrow">Native Mobile</span><h2 class="section-title">Android Application (Qt 6.12)</h2></div>
          <div class="row"><span class="pill pill-blue">${esc(rel.architecture || "arm64-v8a")}</span><span class="pill pill-warn">${esc(rel.build_type || "Debug (Testing)")}</span><span class="pill">${esc(rel.file_size || "69.12 MB")}</span></div>
          <p class="muted" style="margin:0;">Genuine native C++20 / Qt 6.12 / QML Android APK built with real HTTPS FastAPI authentication and page-burn transitions.</p>
          <div class="tiny" style="word-break:break-all;"><strong>SHA-256:</strong> <code>${esc(rel.sha256 || "7e571bc1e03c738fc119aedc62f082b50e48872db6f194fa7abd689bbc3b5631")}</code> <button class="btn btn-sm" type="button" style="min-height:28px;padding:2px 8px;margin-left:4px;" data-copy="${esc(rel.sha256 || "7e571bc1e03c738fc119aedc62f082b50e48872db6f194fa7abd689bbc3b5631")}">Copy</button></div>
          <a class="btn btn-accent btn-block magnetic" href="${esc(apkHref)}" target="_blank" rel="noopener">${I.download("icon-sm")}Download Android APK</a>
        </section>
      </div>

      <section class="surface stack reveal reveal-d1">
        <div><span class="section-eyebrow">Privacy & Hardware</span><h2 class="section-title">Data Controls & Companion Devices</h2></div>
        <div class="row">
          <button id="exportBtn" class="btn" type="button">${I.download("icon-sm")}Export My Data (JSON)</button>
          <button id="wipeBtn" class="btn btn-danger" type="button">Clear Saved Data</button>
          ${!state.isGuest ? `<button id="delAcctBtn" class="btn btn-danger" type="button">Delete Account</button>` : ""}
        </div>
        <div class="grid-3">
          ${state.devices.map((d) => `<div class="list-item" style="flex-direction:column;gap:4px;"><strong>${esc(d.name)}</strong><span class="pill ${d.simulated ? "pill-warn" : "pill-teal"}">${esc(d.connection)}</span><span class="tiny">${esc(d.permission)}${d.simulated ? " • Demo scaffold" : ""}</span></div>`).join("")}
        </div>
      </section>
    `;
  }

  function renderEeg() {
    return `
      <div class="notice notice-warn reveal">${I.activity("icon-svg")}<div><strong>RESEARCH SIMULATION ONLY:</strong> Closed-vocabulary UI simulation — <strong>not</strong> real EEG hardware capture and <strong>not</strong> thought decoding.</div></div>
      <section class="surface stack reveal reveal-d1">
        <div><span class="section-eyebrow">Research Lab</span><h2 class="section-title">Synthetic Signal Monitor (Demo)</h2></div>
        <div class="eeg-scope">
          <svg viewBox="0 0 800 160" width="100%" height="160" role="img" aria-label="Simulated EEG waveform demonstration">
            <path d="M0 50 Q 30 20 60 50 T 120 50 T 180 50 T 240 50 T 300 50 T 360 50 T 420 50 T 480 50 T 540 50 T 600 50 T 660 50 T 720 50 T 800 50" fill="none" stroke="#2DD4BF" stroke-width="2.5"/>
            <path d="M0 110 Q 25 85 50 110 T 100 110 T 150 110 T 200 110 T 250 110 T 300 110 T 350 110 T 400 110 T 450 110 T 500 110 T 550 110 T 600 110 T 650 110 T 700 110 T 750 110 T 800 110" fill="none" stroke="#38BDF8" stroke-width="2" opacity="0.8"/>
          </svg>
        </div>
        <p class="muted" style="margin:0;">This module demonstrates how future assistive BCI adapters would isolate permissions behind explicit consent before interacting with the AAC phrase board.</p>
        <div class="row"><button class="btn btn-primary" type="button" data-go="aac">Open AAC Communication</button><button class="btn" type="button" data-go="home">Return Home</button></div>
      </section>
    `;
  }

  function render() {
    applyThemeTokens();
    renderNav();
    const navMeta = NAV_ITEMS.find((n) => n.id === state.route) || NAV_ITEMS[0];
    $("topbarCrumb").textContent = t(navMeta.group);
    $("topbarTitle").textContent = t(state.route);

    const views = {
      home: renderHome, ask: renderAsk, gov: renderGov, health: renderHealth,
      docs: renderDocs, everyday: renderEveryday, aac: renderAac,
      alerts: renderAlerts, sources: renderSources, access: renderAccess,
      myspace: renderMySpace, eeg: renderEeg,
    };
    const main = $("mainContent");
    const errBanner = state.syncError ? `<div class="notice notice-err"><div><strong>Sync issue:</strong> ${esc(state.syncError)}</div><button id="retrySyncBtn" class="btn btn-sm" type="button" style="margin-left:auto;">Retry</button></div>` : "";
    main.innerHTML = errBanner + (views[state.route] || renderHome)();
    bindRouteEvents();
    if (M) {
      M.observeReveals(main);
      M.bindInteractiveCards(main);
      M.bindScrollEffects();
    }
  }

  function bindRouteEvents() {
    document.querySelectorAll("[data-go]").forEach((b) => (b.onclick = () => navigate(b.dataset.go)));
    document.querySelectorAll("[data-copy]").forEach((b) => (b.onclick = () => copyTextWithFeedback(b.dataset.copy, b)));
    document.querySelectorAll("[data-ncat]").forEach((b) => (b.onclick = () => { state.notifCat = b.dataset.ncat; render(); }));
    document.querySelectorAll("[data-jwiz]").forEach((b) => (b.onclick = () => { const j = state.journeys.find((x) => x.id === b.dataset.jwiz); if (j) openJourneyWizard(j); }));
    if ($("retrySyncBtn")) $("retrySyncBtn").onclick = async () => { await loadAllData(); render(); };
    document.querySelectorAll("[data-action='emergency']").forEach((b) => (b.onclick = openEmergencyModal));
    document.querySelectorAll("[data-rdone]").forEach((b) => (b.onclick = async () => {
      try { await API.completeReminder(b.dataset.rdone); toast("Reminder completed", "ok"); await loadAllData(); render(); } catch (e) { toast(e.message, "err"); }
    }));
    document.querySelectorAll("[data-rdel]").forEach((b) => (b.onclick = async () => {
      try { await API.deleteReminder(b.dataset.rdel); toast("Reminder deleted"); await loadAllData(); render(); } catch (e) { toast(e.message, "err"); }
    }));

    // Ask AI
    document.querySelectorAll("[data-prompt]").forEach((b) => (b.onclick = () => { if ($("askInput")) { $("askInput").value = b.dataset.prompt; $("askInput").focus(); } }));
    if ($("askSendBtn")) $("askSendBtn").onclick = async () => {
      const msg = $("askInput").value.trim();
      if (!msg) return toast("Please enter a message.", "err");
      $("askSendBtn").disabled = true;
      try {
        const res = await API.sendMessage({ message: msg, session_id: state.activeSessionId, language: state.prefs.language, experience_theme: state.prefs.experience_theme });
        state.draftTranscript = ""; state.lastAi = res.response;
        if (res.session_id && res.stored) { state.activeSessionId = res.session_id; state.messages = (await API.listMessages(res.session_id)).items || []; }
        else { state.messages = [...state.messages, { role: "user", content: msg }, { role: "assistant", content: res.response.summary, provider_status: res.response.status }]; }
        state.sessions = (await API.listSessions()).items || [];
        render();
      } catch (e) { toast(e.message, "err"); $("askSendBtn").disabled = false; }
    };
    if ($("askVoiceBtn")) $("askVoiceBtn").onclick = () => {
      const Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (!Rec) return;
      const rec = new Rec();
      rec.lang = state.prefs.language === "hi" ? "hi-IN" : state.prefs.language === "gu" ? "gu-IN" : "en-IN";
      rec.onresult = (ev) => { state.draftTranscript = ev.results[0][0].transcript; if ($("askInput")) $("askInput").value = state.draftTranscript; toast("Transcript captured — edit before sending.", "ok"); };
      rec.onerror = () => toast("Voice input cancelled or denied.", "err");
      rec.start();
    };
    if ($("askNewBtn")) $("askNewBtn").onclick = () => { state.activeSessionId = null; state.messages = []; state.lastAi = null; render(); };
    if ($("storeConvChk")) $("storeConvChk").onchange = (e) => savePref({ store_conversations: e.target.checked });
    document.querySelectorAll("[data-open-ses]").forEach((b) => (b.onclick = async () => { try { state.activeSessionId = b.dataset.openSes; state.messages = (await API.listMessages(state.activeSessionId)).items || []; render(); } catch (e) { toast(e.message, "err"); } }));
    document.querySelectorAll("[data-del-ses]").forEach((b) => (b.onclick = async () => { try { await API.deleteSession(b.dataset.delSes); if (state.activeSessionId === b.dataset.delSes) { state.activeSessionId = null; state.messages = []; } state.sessions = (await API.listSessions()).items || []; toast("Session deleted"); render(); } catch (e) { toast(e.message, "err"); } }));

    // Gov & Journeys
    if ($("govSearchInput")) $("govSearchInput").oninput = (e) => { state.govSearch = e.target.value; render(); };
    if ($("jFilter")) $("jFilter").onchange = (e) => { state.journeyFilter = e.target.value; render(); };
    document.querySelectorAll("[data-start-svc]").forEach((b) => (b.onclick = async () => {
      const svc = state.govServices.find((x) => x.id === b.dataset.startSvc);
      if (!svc) return;
      try { await API.createJourney({ sector: "government", service_code: svc.id, title: svc.title, steps: svc.steps || ["Review requirements", "Prepare documents", "Verify checklist"] }); toast("Journey started", "ok"); await loadAllData(); render(); } catch (e) { toast(e.message, "err"); }
    }));
    if ($("newJourneyBtn")) $("newJourneyBtn").onclick = () => openModal("New Preparation Journey", `<form id="njForm" class="stack"><input id="njTitle" class="input" placeholder="Journey title" required /><select id="njSector" class="input"><option value="government">Government</option><option value="health">Health</option><option value="everyday">Everyday</option></select><input id="njCode" class="input" value="CUSTOM" required /><button class="btn btn-primary" type="submit">Create Journey</button></form>`, (body) => {
      body.querySelector("#njForm").onsubmit = async (ev) => { ev.preventDefault(); try { await API.createJourney({ title: body.querySelector("#njTitle").value.trim(), sector: body.querySelector("#njSector").value, service_code: body.querySelector("#njCode").value.trim() }); closeModal(); toast("Journey created", "ok"); await loadAllData(); render(); } catch (e) { toast(e.message, "err"); } };
    });
    document.querySelectorAll("[data-jstep]").forEach((b) => (b.onclick = () => {
      const [jid, idx, prompt, prev] = b.dataset.jstep.split("|");
      openModal("Update Journey Step", `<form id="jsForm" class="stack"><strong>${esc(prompt)}</strong><textarea id="jsAns">${esc(prev)}</textarea><button class="btn btn-primary" type="submit">Save Completed</button></form>`, (body) => {
        body.querySelector("#jsForm").onsubmit = async (ev) => { ev.preventDefault(); try { await API.saveJourneyStep(jid, { step_index: Number(idx), answer_text: body.querySelector("#jsAns").value.trim(), status: "completed" }); closeModal(); toast("Step saved", "ok"); await loadAllData(); render(); } catch (e) { toast(e.message, "err"); } };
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
    if ($("healthAddForm")) $("healthAddForm").onsubmit = async (ev) => { ev.preventDefault(); try { await API.addHealth(state.healthTab, { name: $("hName").value.trim(), detail: $("hDetail").value.trim() }); toast("Added", "ok"); await loadHealth(); render(); } catch (e) { toast(e.message, "err"); } };
    document.querySelectorAll("[data-hdel]").forEach((b) => (b.onclick = async () => { try { await API.deleteHealth(state.healthTab, b.dataset.hdel); toast("Deleted"); await loadHealth(); render(); } catch (e) { toast(e.message, "err"); } }));
    if ($("allergyForm")) $("allergyForm").onsubmit = async (ev) => { ev.preventDefault(); try { state.allergyResult = await API.allergyPreflight($("algIngredients").value, $("algList").value.split(",").map((x) => x.trim()).filter(Boolean)); render(); } catch (e) { toast(e.message, "err"); } };

    // Docs
    const openDocModal = (doc = null) => openModal(doc ? "Edit Document" : "Add Document", `<form id="dmForm" class="stack"><input id="dmTitle" class="input" placeholder="Document title" value="${esc(doc ? doc.title : "")}" required /><div class="grid-2"><select id="dmCat" class="input">${["General", "Identity", "Address", "Income", "Health", "Education", "Finance"].map((c) => `<option ${doc && doc.category === c ? "selected" : ""}>${c}</option>`).join("")}</select><select id="dmStat" class="input">${["Required", "Added", "Missing", "Expired", "Unclear", "Needs Review"].map((s) => `<option ${doc && doc.status === s ? "selected" : ""}>${s}</option>`).join("")}</select></div><div class="grid-2"><label class="list-item" style="cursor:pointer;"><input type="checkbox" id="dmReq" ${!doc || doc.required ? "checked" : ""} /> Required</label><input id="dmExp" class="input" type="date" value="${esc(doc && doc.expiry_date ? doc.expiry_date : "")}" /></div><textarea id="dmNotes" placeholder="Notes">${esc(doc ? doc.notes : "")}</textarea><button class="btn btn-primary" type="submit">${doc ? "Update" : "Save"} Document</button></form>`, (body) => {
      body.querySelector("#dmForm").onsubmit = async (ev) => {
        ev.preventDefault();
        const payload = { title: body.querySelector("#dmTitle").value.trim(), category: body.querySelector("#dmCat").value, status: body.querySelector("#dmStat").value, required: body.querySelector("#dmReq").checked, expiry_date: body.querySelector("#dmExp").value || null, notes: body.querySelector("#dmNotes").value.trim() };
        try { if (doc) await API.updateDocument(doc.id, payload); else await API.createDocument(payload); closeModal(); toast("Document saved", "ok"); await loadAllData(); render(); } catch (e) { toast(e.message, "err"); }
      };
    });
    if ($("addDocBtn")) $("addDocBtn").onclick = () => openDocModal(null);
    document.querySelectorAll("[data-dinspect]").forEach((row) => {
      const showDoc = (ev) => {
        if (ev.target.closest("button")) return;
        const d = state.documents.find((x) => x.id === row.dataset.dinspect);
        if (!d) return;
        openInspector("DocSense Metadata", d.title, `
          <dl class="kv-grid">
            <dt>Record ID</dt><dd><code class="data-id">${esc(d.id)}</code></dd>
            <dt>Category</dt><dd>${esc(d.category)}</dd>
            <dt>Status</dt><dd><span class="pill">${esc(d.status)}</span></dd>
            <dt>Requirement</dt><dd>${d.required ? "Required" : "Optional"}</dd>
            <dt>Expiry Date</dt><dd>${esc(d.expiry_date || "None recorded")}</dd>
            <dt>Notes</dt><dd>${esc(d.notes || "No notes added.")}</dd>
          </dl>
          <div class="notice notice-warn">Binary file uploads & OCR require external configured providers.</div>
          <div class="row">
            <button id="inspEditDoc" class="btn btn-primary btn-sm" type="button">Edit Metadata</button>
            <button id="inspCopyId" class="btn btn-sm" type="button">Copy ID</button>
          </div>
        `, (body) => {
          body.querySelector("#inspEditDoc").onclick = () => { closeInspector(); openDocModal(d); };
          body.querySelector("#inspCopyId").onclick = (e) => copyTextWithFeedback(d.id, e.currentTarget, "Copy ID");
        });
      };
      row.onclick = showDoc;
      row.onkeydown = (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); showDoc(e); } };
    });
    document.querySelectorAll("[data-dedit]").forEach((b) => (b.onclick = (e) => { e.stopPropagation(); openDocModal(state.documents.find((d) => d.id === b.dataset.dedit)); }));
    document.querySelectorAll("[data-ddel]").forEach((b) => (b.onclick = async (e) => { e.stopPropagation(); try { await API.deleteDocument(b.dataset.ddel); toast("Deleted"); await loadAllData(); render(); } catch (e2) { toast(e2.message, "err"); } }));
    if ($("docFilterBtn")) $("docFilterBtn").onclick = async () => { state.docSearch = $("docSearchInput").value.trim(); state.docCat = $("docCatFilter").value; const res = await API.listDocuments(state.docSearch, state.docCat); state.documents = res.items || []; state.docReadiness = res.readiness || null; render(); };

    // Everyday
    document.querySelectorAll("[data-etab]").forEach((b) => (b.onclick = async () => { state.everydayTab = b.dataset.etab; await loadEveryday(); render(); }));
    if ($("everydayAddForm")) $("everydayAddForm").onsubmit = async (ev) => { ev.preventDefault(); try { await API.addEveryday(state.everydayTab, { name: $("eTitle").value.trim(), detail: $("eDetail").value.trim() }); toast("Saved", "ok"); await loadEveryday(); render(); } catch (e) { toast(e.message, "err"); } };
    document.querySelectorAll("[data-edel]").forEach((b) => (b.onclick = async () => { try { await API.deleteEveryday(state.everydayTab, b.dataset.edel); toast("Deleted"); await loadEveryday(); render(); } catch (e) { toast(e.message, "err"); } }));

    // AAC
    document.querySelectorAll("[data-aac]").forEach((b) => (b.onclick = () => {
      const phrase = b.dataset.aac;
      const ttsReady = typeof window.speechSynthesis !== "undefined";
      openModal("Communication Spotlight", `<div class="stack" style="text-align:center;"><div style="font-size:1.75rem;font-weight:800;padding:28px 14px;background:var(--surface-2);border-radius:18px;">${esc(phrase)}</div><button id="aacSpeak" class="btn btn-primary btn-block" type="button" ${ttsReady ? "" : "disabled"}>${ttsReady ? "Confirm & Speak Aloud" : "TTS Unavailable"}</button><button id="aacClose" class="btn btn-block" type="button">Close</button></div>`, (body) => {
        body.querySelector("#aacClose").onclick = closeModal;
        if (ttsReady) body.querySelector("#aacSpeak").onclick = () => { const u = new SpeechSynthesisUtterance(phrase); u.lang = state.prefs.language === "hi" ? "hi-IN" : state.prefs.language === "gu" ? "gu-IN" : "en-IN"; window.speechSynthesis.speak(u); };
      });
    }));

    // Alerts
    if ($("showArchChk")) $("showArchChk").onchange = async (e) => { state.showArchived = e.target.checked; await loadAllData(); render(); };
    if ($("readAllBtn")) $("readAllBtn").onclick = async () => { await API.markAllNotificationsRead(); toast("All marked read", "ok"); await loadAllData(); render(); };
    document.querySelectorAll("[data-nread]").forEach((b) => (b.onclick = async () => { await API.markNotificationRead(b.dataset.nread); await loadAllData(); render(); }));
    document.querySelectorAll("[data-narch]").forEach((b) => (b.onclick = async () => { await API.archiveNotification(b.dataset.narch); await loadAllData(); render(); }));
    document.querySelectorAll("[data-ndel]").forEach((b) => (b.onclick = async () => { await API.deleteNotification(b.dataset.ndel); await loadAllData(); render(); }));
    if ($("remForm")) $("remForm").onsubmit = async (ev) => { ev.preventDefault(); try { await API.createReminder({ title: $("remTitle").value.trim(), due_at: $("remDue").value, repeat_rule: $("remRepeat").value, category: $("remCat").value.trim() || "general" }); toast("Reminder saved", "ok"); await loadAllData(); render(); } catch (e) { toast(e.message, "err"); } };
    if ($("saveQhBtn")) $("saveQhBtn").onclick = () => savePref({ quiet_hours_start: $("qhStart").value || null, quiet_hours_end: $("qhEnd").value || null });

    // Sources
    if ($("srcSearchBtn")) $("srcSearchBtn").onclick = async () => { state.srcSearch = $("srcSearch").value.trim(); state.sources = (await API.searchEvidence(state.srcSearch)).items || []; render(); };
    document.querySelectorAll("[data-src-rep]").forEach((b) => (b.onclick = () => openModal("Report Source Issue", `<form id="srForm" class="stack"><div class="tiny">Source: <strong>${esc(b.dataset.srcRep)}</strong></div><textarea id="srNote" placeholder="Describe the issue…" required minlength="3"></textarea><button class="btn btn-primary" type="submit">Submit Report</button></form>`, (body) => {
      body.querySelector("#srForm").onsubmit = async (ev) => { ev.preventDefault(); try { await API.reportEvidence(b.dataset.srcRep, body.querySelector("#srNote").value.trim()); closeModal(); toast("Report saved", "ok"); } catch (e) { toast(e.message, "err"); } };
    })));

    // Accessibility & Themes & Motion
    document.querySelectorAll("[data-theme-pick]").forEach((b) => (b.onclick = () => {
      const next = b.dataset.themePick;
      if (M) M.runPageBurn(() => savePref({ experience_theme: next }));
      else savePref({ experience_theme: next });
    }));
    document.querySelectorAll("[data-motion-pick]").forEach((b) => (b.onclick = () => { M.setMode(b.dataset.motionPick); toast(`Cinematic Motion: ${b.dataset.motionPick}`, "ok"); render(); }));
    if ($("accFontScale")) { $("accFontScale").oninput = (e) => { $("accFontVal").textContent = Math.round(e.target.value * 100) + "%"; document.documentElement.style.setProperty("--font-scale", e.target.value); }; $("accFontScale").onchange = (e) => savePref({ font_scale: Number(e.target.value) }); }
    if ($("accLang")) $("accLang").onchange = (e) => savePref({ language: e.target.value });
    if ($("accAppearance")) $("accAppearance").onchange = (e) => savePref({ appearance: e.target.value });
    if ($("accSurface")) $("accSurface").onchange = (e) => savePref({ surface_mode: e.target.value });
    if ($("accDensity")) $("accDensity").onchange = (e) => savePref({ card_density: e.target.value });
    if ($("accMotion")) $("accMotion").onchange = (e) => savePref({ reduced_motion: e.target.checked });
    if ($("accTransp")) $("accTransp").onchange = (e) => savePref({ reduced_transparency: e.target.checked });
    if ($("accSimple")) $("accSimple").onchange = (e) => savePref({ simple_language: e.target.checked });

    // My Space
    if ($("profileForm")) $("profileForm").onsubmit = async (ev) => { ev.preventDefault(); try { const res = await API.saveProfile({ display_name: $("profName").value.trim(), emergency_contact: $("profEmerg").value.trim(), preferred_hospital: $("profHosp").value.trim() }); state.profile = res.profile || state.profile; toast("Profile updated", "ok"); render(); } catch (e) { toast(e.message, "err"); } };
    if ($("exportBtn")) $("exportBtn").onclick = async () => { try { const data = await API.exportData(); const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" }); const u = URL.createObjectURL(blob); const a = document.createElement("a"); a.href = u; a.download = "civicsense-export.json"; a.click(); URL.revokeObjectURL(u); toast("Export downloaded", "ok"); } catch (e) { toast(e.message, "err"); } };
    if ($("wipeBtn")) $("wipeBtn").onclick = () => openModal("Clear All Saved Data", `<div class="stack"><div class="notice notice-err">Permanently deletes your saved records across all domains.</div><button id="confirmWipe" class="btn btn-danger btn-block" type="button">Confirm Permanent Delete</button></div>`, (body) => { body.querySelector("#confirmWipe").onclick = async () => { try { await API.deleteAllData(); closeModal(); toast("Records cleared", "ok"); await loadAllData(); render(); } catch (e) { toast(e.message, "err"); } }; });
    if ($("delAcctBtn")) $("delAcctBtn").onclick = () => openModal("Delete Account", `<div class="stack"><div class="notice notice-err">Permanently deletes your account and all data.</div><button id="confirmDelAcct" class="btn btn-danger btn-block" type="button">Confirm Account Deletion</button></div>`, (body) => { body.querySelector("#confirmDelAcct").onclick = async () => { try { await API.deleteAccount(); API.setAccessToken(null); state.user = null; closeModal(); showView("auth"); toast("Account deleted", "ok"); } catch (e) { toast(e.message, "err"); } }; });
  }

  // --- Landing Page Interactive Controls ---
  const enterAuthFromLanding = () => { if (M) M.runPageBurn(() => showView("auth")); else showView("auth"); };
  const enterGuestFromLanding = async () => {
    API.setAccessToken(null); state.user = null; state.isGuest = true;
    await loadAllData();
    if (M) M.runPageBurn(() => { showView("app"); render(); });
    else { showView("app"); render(); }
  };
  if ($("lnSignInTop")) $("lnSignInTop").onclick = enterAuthFromLanding;
  if ($("lnOpenAuth")) $("lnOpenAuth").onclick = enterAuthFromLanding;
  if ($("lnCtaAuth")) $("lnCtaAuth").onclick = enterAuthFromLanding;
  if ($("lnGuestTop")) $("lnGuestTop").onclick = enterGuestFromLanding;
  if ($("lnLaunchGuest")) $("lnLaunchGuest").onclick = enterGuestFromLanding;
  if ($("lnCtaGuest")) $("lnCtaGuest").onclick = enterGuestFromLanding;
  if ($("lnStoryCta")) $("lnStoryCta").onclick = enterGuestFromLanding;
  if ($("lnBurnDemo")) $("lnBurnDemo").onclick = () => { if (M) M.runPageBurn(() => toast("Signature page-burning transition active", "ok")); };
  const toggleAppearance = () => {
    state.prefs.appearance = state.prefs.appearance === "dark" ? "light" : "dark";
    applyThemeTokens();
  };
  if ($("lnDarkToggle")) $("lnDarkToggle").onclick = toggleAppearance;
  if ($("lnDarkToggleTop")) $("lnDarkToggleTop").onclick = toggleAppearance;
  if ($("quickDarkBtn")) $("quickDarkBtn").onclick = () => savePref({ appearance: state.prefs.appearance === "dark" ? "light" : "dark" });

  // Interactive landing checklist pill
  if ($("lnFloatTask")) {
    let taskDone = true;
    $("lnFloatTask").onclick = () => {
      taskDone = !taskDone;
      $("lnFloatTaskIcon").textContent = taskDone ? "✓" : "";
      $("lnFloatTaskIcon").style.background = taskDone ? "var(--cs-success)" : "var(--surface-3)";
      $("lnFloatTaskTxt").textContent = taskDone ? "Passport metadata ready" : "Mark metadata ready";
    };
  }

  // Interactive mini command palette preview on landing page
  if ($("lnMiniCmdList") && $("lnMiniCmdFilter")) {
    const DEMO_CMDS = [
      { label: "Open Government Services (Need2Path)", tag: "Navigate" },
      { label: "Ask BhashaBridge AI (EN · HI · GU)", tag: "AI" },
      { label: "Switch Theme → Kids Play & Discover", tag: "Theme" },
      { label: "Switch Theme → Wonderland Sanctuary", tag: "Theme" },
      { label: "Toggle Dark / Light Appearance", tag: "Display" },
      { label: "Open Emergency Plan (tel:112)", tag: "Safety" },
    ];
    const renderMini = (q = "") => {
      const ql = q.toLowerCase().trim();
      const rows = DEMO_CMDS.filter((c) => !ql || c.label.toLowerCase().includes(ql) || c.tag.toLowerCase().includes(ql));
      $("lnMiniCmdList").innerHTML = rows.length
        ? rows.map((c) => `<div class="ln-mini-cmd-row" data-mini-cmd="1"><span>${esc(c.label)}</span><span class="pill">${esc(c.tag)}</span></div>`).join("")
        : `<div class="ln-mini-cmd-row" style="color:var(--tx-3);">No matching commands.</div>`;
      $("lnMiniCmdList").querySelectorAll("[data-mini-cmd]").forEach((el) => (el.onclick = enterGuestFromLanding));
    };
    renderMini("");
    $("lnMiniCmdFilter").oninput = (e) => renderMini(e.target.value);
  }
  document.querySelectorAll("[data-ln-theme]").forEach((btn) => (btn.onclick = () => {
    const next = btn.dataset.lnTheme;
    document.querySelectorAll("[data-ln-theme]").forEach((x) => x.classList.toggle("active", x.dataset.lnTheme === next));
    if (M) M.runPageBurn(() => { state.prefs.experience_theme = next; applyThemeTokens(); });
    else { state.prefs.experience_theme = next; applyThemeTokens(); }
  }));
  const STORY_DATA = [
    { badge: "Step 01 • BhashaBridge", title: "Speak naturally. Always stay in control.", body: "Automatic script detection switches between English, Hindi, and Gujarati instantly — with honest provider status and a consent toggle for saving history." },
    { badge: "Step 02 • Need2Path + EvidenceLock", title: "Grounded pathways without guesswork.", body: "Deterministic workflow steps guide citizens through document readiness while clearly marking demo packs separately from official eligibility." },
    { badge: "Step 03 • DocSense + AccessCore", title: "Built for calm action & real accessibility.", body: "Track expiring records, manage recurring reminders, use large multilingual AAC speech tiles, or open tel:112 strictly after explicit confirmation." },
  ];
  document.querySelectorAll("[data-story]").forEach((btn) => (btn.onclick = () => {
    const idx = Number(btn.dataset.story);
    document.querySelectorAll("[data-story]").forEach((x) => x.classList.toggle("active", x === btn));
    const d = STORY_DATA[idx] || STORY_DATA[0];
    const panel = $("lnStoryPanel");
    if (panel) {
      panel.innerHTML = `<span class="pill" style="align-self:flex-start;background:rgba(255,207,67,0.2);color:#FFE38A;border-color:rgba(255,207,67,0.4);">${d.badge}</span><h3>${d.title}</h3><p>${d.body}</p><button type="button" class="btn btn-yellow" style="align-self:flex-start;" id="lnStoryCta2">Open Live Workspace →</button>`;
      panel.querySelector("#lnStoryCta2").onclick = enterGuestFromLanding;
    }
  }));

  // --- Shell Events ---
  $("skipSplash").onclick = () => showView("landing");
  $("modalCloseBtn").onclick = closeModal;
  $("modalBackdrop").onclick = (e) => { if (e.target === $("modalBackdrop")) closeModal(); };
  if ($("inspectorCloseBtn")) $("inspectorCloseBtn").onclick = closeInspector;
  if ($("inspectorBackdrop")) $("inspectorBackdrop").onclick = (e) => { if (e.target === $("inspectorBackdrop")) closeInspector(); };
  $("menuOpenBtn").onclick = () => $("mobileDrawer").classList.add("open");
  $("menuCloseBtn").onclick = () => $("mobileDrawer").classList.remove("open");
  $("mobileDrawer").onclick = (e) => { if (e.target === $("mobileDrawer")) $("mobileDrawer").classList.remove("open"); };
  $("sidebarCollapseBtn").onclick = () => $("mainApp").classList.toggle("sidebar-collapsed");
  $("cmdOpenBtn").onclick = openCommandPalette;
  if ($("railCmdBtn")) $("railCmdBtn").onclick = openCommandPalette;
  if ($("fabAskBtn")) $("fabAskBtn").onclick = () => navigate("ask");
  if ($("fabCmdBtn")) $("fabCmdBtn").onclick = openCommandPalette;
  if ($("fabTopBtn")) $("fabTopBtn").onclick = () => window.scrollTo({ top: 0, behavior: "smooth" });
  document.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); openCommandPalette(); }
    if (e.key === "Escape") { closeModal(); closeInspector(); $("mobileDrawer").classList.remove("open"); }
  });

  $("quickLang").onchange = (e) => savePref({ language: e.target.value });
  $("quickTheme").onchange = (e) => { const next = e.target.value; if (M) M.runPageBurn(() => savePref({ experience_theme: next })); else savePref({ experience_theme: next }); };

  $("togglePw").onclick = () => { const f = $("authPass"); f.type = f.type === "password" ? "text" : "password"; $("togglePw").textContent = f.type === "password" ? "Show password" : "Hide password"; };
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
    try { const out = await API.requestPasswordReset(email); setAuthMsg(out.message, out.email_delivery === "unavailable" ? "warn" : "ok"); } catch (e) { setAuthMsg(e.message, "err"); }
  };
  $("authForm").onsubmit = async (ev) => {
    ev.preventDefault();
    const email = $("authEmail").value.trim(), password = $("authPass").value;
    if (!email || !email.includes("@")) return setAuthMsg("Please enter a valid email address.", "err");
    if (password.length < 8) return setAuthMsg("Password must be at least 8 characters.", "err");
    $("authSubmit").disabled = true;
    try {
      if (state.authMode === "register") {
        const reg = await API.register({ display_name: $("authName").value.trim() || email.split("@")[0], email, password });
        setAuthMsg(reg.message + " Signing you in…", "ok");
      }
      const res = await API.login({ email, password, remember_device: $("authRemember").checked });
      state.user = res.user; state.isGuest = false;
      if (res.session && res.session.access_token) API.setAccessToken(res.session.access_token);
      await loadAllData();
      if (M) M.runPageBurn(() => { showView("app"); render(); });
      else { showView("app"); render(); }
    } catch (e) { setAuthMsg(e.message, "err"); } finally { $("authSubmit").disabled = false; }
  };
  $("guestBtn").onclick = async () => {
    API.setAccessToken(null); state.user = null; state.isGuest = true;
    await loadAllData();
    if (M) M.runPageBurn(() => { showView("app"); render(); });
    else { showView("app"); render(); }
  };
  $("signOutBtn").onclick = async () => {
    try { await API.logout(); } catch (_) {}
    API.setAccessToken(null); state.user = null; state.isGuest = false;
    showView("auth");
  };
  API.onAuthExpired(() => { state.user = null; toast("Session expired — please sign in again.", "err"); showView("auth"); });

  runStartup();
})();
