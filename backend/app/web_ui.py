"""Self-contained zero-CDN v6.0 live app (/) with Entry Experience (Splash + Sign-In) & API Explorer (/docs).

Uses the local illustration served from /static/civic-community-illustration.webp.
Every auth, preference, journey, document, reminder, notification, evidence, and
communication control executes against the real FastAPI + SQLite backend.
"""

LIVE_APP_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>CivicSense Access — Entry & Live App</title>
<style>
  :root {
    --navy: #18345B; --deep: #234C78; --blue: #2B8FD7; --teal: #12A99A;
    --yellow: #FFCF43; --red: #ED514B; --coral: #FF7C64;
    --cream: #FFF8EE; --paper: #FFFDF9; --slate: #64748B;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans", "Noto Sans Devanagari", "Noto Sans Gujarati", sans-serif;
    background: var(--cream); color: var(--navy); line-height: 1.45;
  }
  /* --- Splash Preloader --- */
  #splashView {
    min-height: 100vh; display: flex; align-items: center; justify-content: center; padding: 24px 16px;
    background: linear-gradient(150deg, #142C4D 0%, #1C4773 58%, #146B75 100%);
    color: #FFFFFF;
  }
  .splash-card { max-width: 680px; width: 100%; text-align: center; }
  .brand-lockup { display: inline-flex; align-items: center; gap: 12px; margin-bottom: 18px; }
  .brand-mark {
    width: 48px; height: 48px; border-radius: 16px; background: var(--yellow); color: var(--navy);
    display: inline-flex; align-items: center; justify-content: center; font-size: 26px; font-weight: 900;
  }
  .splash-img {
    width: 100%; max-height: 250px; object-fit: cover; border-radius: 20px;
    border: 2px solid rgba(255,255,255,0.22); margin-bottom: 18px;
  }
  .progress-track { width: 100%; height: 10px; border-radius: 999px; background: rgba(255,255,255,0.26); overflow: hidden; margin: 16px 0 8px; }
  .progress-fill { height: 100%; width: 0%; background: linear-gradient(90deg, var(--yellow), var(--red)); transition: width 0.25s ease; }

  /* --- Sign-In View --- */
  #authView {
    min-height: 100vh; display: none; align-items: center; justify-content: center; padding: 24px 16px;
    background: var(--cream);
  }
  .auth-grid {
    max-width: 980px; width: 100%; display: grid; grid-template-columns: 1fr; gap: 20px;
    background: var(--paper); border: 1px solid rgba(24,52,91,0.12); border-radius: 24px; padding: 22px;
    box-shadow: 0 18px 48px rgba(24,52,91,0.10);
  }
  @media (min-width: 820px) { .auth-grid { grid-template-columns: 1.05fr 1fr; padding: 30px; align-items: center; } }
  .auth-img { width: 100%; border-radius: 18px; border: 1px solid rgba(43,143,215,0.22); display: block; }
  .btn-yellow {
    width: 100%; min-height: 50px; border: none; border-radius: 13px; cursor: pointer;
    background: linear-gradient(180deg, #FFCF43, #FFB934); color: var(--navy);
    font: inherit; font-weight: 800; font-size: 14px;
  }
  .btn-teal {
    width: 100%; min-height: 46px; border: 1px solid #9ADBD2; border-radius: 13px; cursor: pointer;
    background: #EAF8F5; color: #0F6E66; font: inherit; font-weight: 700; font-size: 13px;
  }
  .field-lbl { display: block; font-size: 12px; font-weight: 700; color: #344B66; margin: 10px 0 4px; }
  .input, select, textarea {
    width: 100%; min-height: 44px; padding: 9px 12px; border-radius: 11px;
    border: 1px solid #CBD5E1; font: inherit; font-size: 13px; background: #FFFFFF; color: var(--navy);
  }
  .input:focus { outline: 2px solid var(--blue); border-color: var(--blue); }
  .auth-msg { font-size: 13px; padding: 8px 10px; border-radius: 10px; background: #F1F5F9; color: #334155; margin: 10px 0; }
  .auth-msg.err { background: #FEE2E2; color: #991B1B; }
  .auth-msg.ok { background: #DCFCE7; color: #166534; }
  .link-btn { background: none; border: none; color: var(--blue); font: inherit; font-size: 12px; font-weight: 700; cursor: pointer; padding: 4px; }

  /* --- Main App Shell --- */
  #mainApp { display: none; min-height: 100vh; background: #EAF0F6; }
  .shell { max-width: 1220px; margin: 0 auto; padding: 16px 14px 40px; display: grid; grid-template-columns: 1fr; gap: 18px; align-items: start; }
  @media (min-width: 960px) { .shell { grid-template-columns: 350px 1fr; } }
  .panel { background: #FFFFFF; border: 1px solid rgba(22,52,91,0.14); border-radius: 20px; padding: 16px; box-shadow: 0 8px 26px rgba(22,52,91,0.06); }
  .row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
  .grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
  .grid3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; }
  .btn { min-height: 40px; padding: 6px 11px; border-radius: 11px; border: 1px solid rgba(22,52,91,0.18); background: #FFFFFF; color: #0F172A; font: inherit; font-size: 13px; font-weight: 600; cursor: pointer; }
  .btn-sm { min-height: 32px; padding: 4px 8px; font-size: 12px; }
  .btn-active { border-color: var(--teal); background: rgba(18,169,154,0.14); }
  .btn-danger { background: var(--red); color: #FFFFFF; border: none; }
  .pill { display: inline-block; font-size: 11px; font-weight: 700; padding: 3px 9px; border-radius: 999px; }
  .app-window { border-radius: 24px; border: 5px solid #1E293B; overflow: hidden; display: flex; flex-direction: column; min-height: 700px; box-shadow: 0 20px 50px rgba(15,23,42,0.16); }
  .aw-head { padding: 12px 16px; display: flex; justify-content: space-between; align-items: center; gap: 8px; }
  .aw-body { flex: 1; padding: 14px 16px; display: flex; flex-direction: column; gap: 12px; overflow-y: auto; }
  .aw-nav { padding: 8px; display: grid; grid-template-columns: repeat(6, 1fr); gap: 4px; }
  .aw-nav button { min-height: 44px; border: 1px solid transparent; background: transparent; color: inherit; border-radius: 10px; font: inherit; font-size: 11px; font-weight: 700; cursor: pointer; }
  .card { padding: 14px; border: 1px solid transparent; }
  .kpi-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
  @media (max-width: 640px) { .kpi-grid { grid-template-columns: repeat(2, 1fr); } .aw-nav { grid-template-columns: repeat(3, 1fr); } }
  .kpi { padding: 10px; border-radius: 12px; border: 1px solid rgba(100,116,139,0.22); text-align: center; }
  .kpi .num { font-size: 20px; font-weight: 800; }
  .item-row { display: flex; justify-content: space-between; align-items: center; gap: 8px; padding: 9px 10px; border-radius: 10px; border: 1px solid rgba(100,116,139,0.22); font-size: 13px; margin-top: 6px; }
  .muted { opacity: 0.78; font-size: 12px; }
  .lbl { font-size: 12px; font-weight: 700; color: #475569; margin: 12px 0 6px; }
  .toast { position: fixed; bottom: 16px; right: 16px; background: #0F172A; color: #F8FAFC; padding: 10px 16px; border-radius: 12px; font-size: 13px; font-weight: 600; display: none; z-index: 999; }
  .toast.err { background: #991B1B; }
</style>
</head>
<body>

<!-- 1. SPLASH / PRELOADER (Real startup checks) -->
<section id="splashView" aria-live="polite">
  <div class="splash-card">
    <div class="brand-lockup">
      <div class="brand-mark">✓</div>
      <div style="font-size:26px;font-weight:800;">CivicSense <span style="color:var(--yellow);">Access</span></div>
    </div>
    <img class="splash-img" src="/static/civic-community-illustration.webp" alt="Diverse community supported by CivicSense Access" />
    <h1 style="margin:0 0 8px;font-size:28px;line-height:1.2;">Making everyday life feel more accessible.</h1>
    <p id="splashStatus" style="margin:0;color:#E5F0F8;font-size:14px;">Checking local backend and database readiness…</p>
    <div class="progress-track"><div id="splashBar" class="progress-fill"></div></div>
    <div class="row" style="justify-content:space-between;">
      <span id="splashPct" style="font-weight:700;color:#FFF0BB;">0%</span>
      <span style="font-size:12px;color:#CBD5E1;">One app. More ways to belong.</span>
      <button id="skipSplash" class="btn btn-sm" style="background:rgba(255,255,255,0.16);color:#FFF;border-color:rgba(255,255,255,0.4);">Continue</button>
    </div>
  </div>
</section>

<!-- 2. SIGN-IN / REGISTER / GUEST -->
<section id="authView">
  <div class="auth-grid">
    <div>
      <div class="brand-lockup" style="margin-bottom:12px;">
        <div class="brand-mark">✓</div>
        <div style="font-size:22px;font-weight:800;color:var(--navy);">CivicSense <span style="color:var(--red);">Access</span></div>
      </div>
      <img class="auth-img" src="/static/civic-community-illustration.webp" alt="Inclusive community and helpful assistant illustration" />
      <p style="font-size:13px;color:var(--slate);margin:12px 0 0;">
        Protected by <strong>Argon2id</strong> password hashing, rotated refresh sessions, and strict profile-scoped SQLite storage.
      </p>
    </div>
    <div>
      <h2 id="authHeading" style="margin:0 0 4px;font-size:26px;">Welcome back</h2>
      <div id="authMsg" class="auth-msg">Sign in to access your saved CivicSense records.</div>

      <div id="nameWrap" style="display:none;">
        <label class="field-lbl" for="authName">Full name</label>
        <input id="authName" class="input" type="text" placeholder="Your name" />
      </div>
      <label class="field-lbl" for="authEmail">Email address</label>
      <input id="authEmail" class="input" type="email" autocomplete="email" placeholder="you@example.com" />
      <label class="field-lbl" for="authPass">Password (at least 8 characters)</label>
      <input id="authPass" class="input" type="password" autocomplete="current-password" placeholder="••••••••" />

      <div class="row" style="justify-content:space-between;margin:8px 0 12px;">
        <label style="font-size:12px;color:#344B66;display:flex;align-items:center;gap:6px;">
          <input type="checkbox" id="authRemember" /> Remember this device
        </label>
        <button id="togglePw" class="link-btn" type="button">Show password</button>
      </div>

      <button id="authSubmit" class="btn-yellow">Sign in securely →</button>
      <div style="height:8px;"></div>
      <button id="guestBtn" class="btn-teal">Explore as a guest (Restricted preview)</button>

      <div class="row" style="justify-content:space-between;margin-top:10px;">
        <button id="forgotBtn" class="link-btn" type="button">Forgot password?</button>
        <button id="modeToggleBtn" class="link-btn" type="button">Create account</button>
      </div>
      <div style="margin-top:10px;text-align:center;">
        <a href="/docs" class="link-btn" style="text-decoration:none;">Open Live API Explorer (/docs)</a>
      </div>
    </div>
  </div>
</section>

<!-- 3. MAIN AUTHENTICATED / GUEST APP -->
<section id="mainApp">
  <div class="shell">
    <div class="panel">
      <div class="row" style="justify-content:space-between;">
        <span id="sessionBadge" class="pill" style="background:rgba(18,169,154,0.16);color:#0F6E66;">Guest Mode</span>
        <button id="signOutBtn" class="btn btn-sm">Sign out</button>
      </div>
      <h1 style="margin:8px 0 2px;font-size:20px;">CivicSense Access</h1>
      <div id="userInfo" class="muted">One shared SQLite backend • Six engines</div>

      <div class="lbl">Experience Theme (Saved to DB)</div>
      <div class="grid3">
        <button class="btn btn-sm" data-exp="kids_play">Kids</button>
        <button class="btn btn-sm" data-exp="everyday_life">Everyday</button>
        <button class="btn btn-sm" data-exp="wonderland">Wonderland</button>
      </div>

      <div class="lbl">Language (BhashaBridge)</div>
      <div class="grid3">
        <button class="btn btn-sm" data-lang="en">EN</button>
        <button class="btn btn-sm" data-lang="hi">हिन्दी</button>
        <button class="btn btn-sm" data-lang="gu">ગુજરાતી</button>
      </div>

      <div class="lbl">Surface Mode</div>
      <div class="grid3">
        <button class="btn btn-sm" data-surf="adaptive_glass">Glass</button>
        <button class="btn btn-sm" data-surf="solid">Solid</button>
        <button class="btn btn-sm" data-surf="high_contrast">Contrast</button>
      </div>

      <div class="lbl">Display</div>
      <div class="grid2">
        <button class="btn btn-sm" id="toggleDark">Light</button>
        <button class="btn btn-sm" id="toggleMotion">Motion: On</button>
      </div>
      <div id="dbHealthBox" style="margin-top:12px;padding-top:10px;border-top:1px solid rgba(22,52,91,0.12);font-size:12px;color:#475569;"></div>
    </div>

    <div id="appWin" class="app-window">
      <header id="awHead" class="aw-head"></header>
      <main id="awBody" class="aw-body"></main>
      <nav id="awNav" class="aw-nav"></nav>
    </div>
  </div>
</section>

<div id="toast" class="toast"></div>

<script>
const THEMES = {
  kids_play: {
    name: "Kids Play & Discover", radius: 20,
    light: { bg: "linear-gradient(155deg,#E0F2FE,#FDF4E3 55%,#DCFCE7)", card: "#FFFFFF", text: "#0F2942", primary: "#0284C7", accent: "#12A99A", border: "rgba(2,132,199,0.24)" },
    dark:  { bg: "linear-gradient(155deg,#0F1D36,#162A4D 60%,#1E293B)", card: "#1B335C", text: "#F8FAFC", primary: "#38BDF8", accent: "#FFCF43", border: "rgba(125,211,252,0.34)" }
  },
  everyday_life: {
    name: "Everyday Life", radius: 14,
    light: { bg: "linear-gradient(155deg,#F1F5F9,#E6F4F3 55%,#EEF2FF)", card: "#FFFFFF", text: "#18345B", primary: "#18345B", accent: "#12A99A", border: "rgba(24,52,91,0.16)" },
    dark:  { bg: "linear-gradient(155deg,#0B1628,#0F2038 60%,#0F172A)", card: "#13233D", text: "#F8FAFC", primary: "#38BDF8", accent: "#2DD4BF", border: "rgba(148,163,184,0.26)" }
  },
  wonderland: {
    name: "Wonderland Experience", radius: 18,
    light: { bg: "linear-gradient(160deg,#FBF8F1,#EEF4F1 55%,#F3EFF8)", card: "#FFFEF9", text: "#1A314A", primary: "#2E6F65", accent: "#7E6BA6", border: "rgba(26,49,74,0.18)" },
    dark:  { bg: "linear-gradient(160deg,#18222C,#1E2D36 60%,#242130)", card: "#22313F", text: "#F9F6EE", primary: "#7DB3A4", accent: "#D8B4F8", border: "rgba(230,226,214,0.28)" }
  }
};

const state = {
  authMode: "login",
  user: null,
  isGuest: false,
  profileId: "local-default",
  prefs: { experience_theme: "everyday_life", language: "en", appearance: "light", surface_mode: "adaptive_glass", font_scale: 1.0, reduced_motion: false },
  tab: "home",
  summary: null, dbHealth: null, journeys: [], documents: [], reminders: [], notifications: [], unread: 0, sources: [], lastAi: null, sessionId: null
};

const $ = id => document.getElementById(id);
const esc = s => String(s ?? "").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
function toast(msg, isErr = false) { const el = $("toast"); el.textContent = msg; el.className = "toast" + (isErr ? " err" : ""); el.style.display = "block"; clearTimeout(window._tt); window._tt = setTimeout(() => { el.style.display = "none"; }, 2600); }
async function api(url, opts = {}) {
  const res = await fetch(url, { credentials: "same-origin", headers: { "Content-Type": "application/json", "X-Profile-Id": state.profileId, ...(opts.headers || {}) }, ...opts });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || `HTTP ${res.status}`);
  return data;
}

function showView(name) {
  $("splashView").style.display = name === "splash" ? "flex" : "none";
  $("authView").style.display = name === "auth" ? "flex" : "none";
  $("mainApp").style.display = name === "app" ? "block" : "none";
}

function setSplash(pct, msg) {
  $("splashBar").style.width = pct + "%";
  $("splashPct").textContent = Math.round(pct) + "%";
  $("splashStatus").textContent = msg;
}

async function runStartup() {
  showView("splash");
  try {
    setSplash(25, "Checking API health…");
    await api("/healthz");
    setSplash(55, "Checking SQLite database & migrations…");
    state.dbHealth = await api("/api/v1/health/db");
    setSplash(80, "Restoring authenticated session…");
    try {
      const me = await api("/api/v1/auth/me");
      state.user = me.user; state.isGuest = false; state.profileId = me.user.id;
      setSplash(100, "Session restored. Opening your space…");
      await refreshAll(); showView("app");
      return;
    } catch (_) {
      setSplash(100, "Ready — please sign in or continue as guest.");
      setTimeout(() => showView("auth"), 180);
    }
  } catch (e) {
    setSplash(100, "Backend unavailable: " + e.message + " — you can still inspect the UI.");
  }
}

function setAuthMessage(msg, type = "") {
  const el = $("authMsg"); el.textContent = msg; el.className = "auth-msg" + (type ? " " + type : "");
}

$("skipSplash").onclick = () => showView("auth");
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
  setAuthMessage(reg ? "Create a local account protected with Argon2id hashing." : "Sign in to access your saved CivicSense records.");
};
$("forgotBtn").onclick = async () => {
  const email = $("authEmail").value.trim() || "user@example.com";
  try {
    const out = await api("/api/v1/auth/password-reset/request", { method: "POST", body: JSON.stringify({ email }) });
    setAuthMessage(out.message, out.email_delivery === "unavailable" ? "err" : "ok");
  } catch (e) { setAuthMessage(e.message, "err"); }
};
$("authSubmit").onclick = async () => {
  const email = $("authEmail").value.trim(), password = $("authPass").value;
  if (!email || !email.includes("@")) return setAuthMessage("Please enter a valid email address.", "err");
  if (password.length < 8) return setAuthMessage("Password must be at least 8 characters.", "err");
  try {
    if (state.authMode === "register") {
      const display_name = $("authName").value.trim() || email.split("@")[0];
      const reg = await api("/api/v1/auth/register", { method: "POST", body: JSON.stringify({ display_name, email, password }) });
      setAuthMessage(reg.message + " Signing you in…", "ok");
    }
    const login = await api("/api/v1/auth/login", { method: "POST", body: JSON.stringify({ email, password, remember_device: $("authRemember").checked }) });
    state.user = login.user; state.isGuest = false; state.profileId = login.user.id;
    await refreshAll(); showView("app");
  } catch (e) { setAuthMessage(e.message, "err"); }
};
$("guestBtn").onclick = async () => {
  state.user = null; state.isGuest = true; state.profileId = "local-default";
  await refreshAll(); showView("app");
};
$("signOutBtn").onclick = async () => {
  try { await api("/api/v1/auth/logout", { method: "POST", body: "{}" }); } catch (_) {}
  state.user = null; state.isGuest = false; state.profileId = "local-default";
  showView("auth");
};

function getPalette() {
  const t = THEMES[state.prefs.experience_theme] || THEMES.everyday_life;
  const dark = state.prefs.appearance === "dark";
  if (state.prefs.surface_mode === "high_contrast") {
    return dark ? { bg:"#000", card:"#000", text:"#FFF", primary:"#00E5FF", accent:"#FFD600", border:"#FFF" }
                : { bg:"#FFF", card:"#FFF", text:"#000", primary:"#003366", accent:"#00665C", border:"#000" };
  }
  return dark ? t.dark : t.light;
}

async function refreshAll() {
  try {
    const [prefs, dbH, sum, jrn, docs, rem, ntf, ev] = await Promise.all([
      api("/api/v1/preferences"), api("/api/v1/health/db"), api("/api/v1/dashboard/summary"),
      api("/api/v1/journeys"), api("/api/v1/documents"), api("/api/v1/reminders"),
      api("/api/v1/notifications"), api("/api/v1/evidence/search")
    ]);
    state.prefs = prefs; state.dbHealth = dbH; state.summary = sum;
    state.journeys = jrn.items || []; state.documents = docs.items || [];
    state.reminders = rem.items || []; state.notifications = ntf.items || [];
    state.unread = ntf.unread_count || 0; state.sources = ev.items || [];
    render();
  } catch (e) { toast(e.message, true); }
}

async function savePref(patch) {
  try { state.prefs = await api("/api/v1/preferences", { method: "PUT", body: JSON.stringify(patch) }); toast("Saved to SQLite"); render(); }
  catch (e) { toast(e.message, true); }
}

function render() {
  $("sessionBadge").textContent = state.isGuest ? "Guest Mode (Local Demo)" : `Signed in: ${state.user ? state.user.display_name : "Account"}`;
  $("userInfo").textContent = state.user ? `${state.user.email} • Profile ${state.profileId}` : "Restricted guest preview — create an account for private profile isolation.";
  document.querySelectorAll("[data-exp]").forEach(b => b.classList.toggle("btn-active", b.dataset.exp === state.prefs.experience_theme));
  document.querySelectorAll("[data-lang]").forEach(b => b.classList.toggle("btn-active", b.dataset.lang === state.prefs.language));
  document.querySelectorAll("[data-surf]").forEach(b => b.classList.toggle("btn-active", b.dataset.surf === state.prefs.surface_mode));
  $("toggleDark").textContent = state.prefs.appearance === "dark" ? "Dark" : "Light";
  $("toggleMotion").textContent = state.prefs.reduced_motion ? "Motion: Off" : "Motion: On";
  if (state.dbHealth) $("dbHealthBox").innerHTML = `<strong>Schema:</strong> ${esc((state.dbHealth.schema_versions||[]).join(", "))}`;

  const t = THEMES[state.prefs.experience_theme] || THEMES.everyday_life;
  const p = getPalette(); const bw = state.prefs.surface_mode === "high_contrast" ? "2px" : "1px";
  const cs = `background:${p.card};border:${bw} solid ${p.border};border-radius:${t.radius}px;`;
  const pbtn = `background:${p.primary};color:#FFF;border:none;border-radius:10px;min-height:40px;padding:6px 12px;font:inherit;font-size:13px;font-weight:700;cursor:pointer;`;
  const win = $("appWin"); win.style.background = p.bg; win.style.color = p.text;
  $("awHead").style.background = p.card; $("awHead").style.borderBottom = `${bw} solid ${p.border}`;
  $("awHead").innerHTML = `<div><strong>CivicSense • ${esc(t.name)}</strong><div class="muted">${esc(state.prefs.language.toUpperCase())} • Live SQLite</div></div><span class="pill" style="background:${p.accent};color:#FFF;">${state.unread} Unread</span>`;

  let html = "";
  if (state.tab === "home") {
    const s = state.summary || { journeys:{pending:0}, documents:{readiness_percent:0}, reminders:{pending:0}, notifications:{unread:0}, recent_activity:[] };
    html = `<div class="card" style="${cs}"><div style="font-weight:800;font-size:17px;margin-bottom:8px;">Live Dashboard (SQLite)</div><div class="kpi-grid">
      <div class="kpi"><div class="num" style="color:${p.primary};">${s.journeys.pending}</div><div class="muted">Active Journeys</div></div>
      <div class="kpi"><div class="num" style="color:${p.accent};">${s.documents.readiness_percent}%</div><div class="muted">Doc Readiness</div></div>
      <div class="kpi"><div class="num" style="color:${p.primary};">${s.reminders.pending}</div><div class="muted">Reminders</div></div>
      <div class="kpi"><div class="num" style="color:${p.accent};">${s.notifications.unread}</div><div class="muted">Unread</div></div>
    </div></div>`;
  } else if (state.tab === "journeys") {
    html = `<div class="card" style="${cs}"><strong>Start Journey</strong><div class="grid2" style="margin-top:8px;"><input id="jTitle" class="input" placeholder="Title" /><select id="jSector"><option value="government">Government</option><option value="health">Health</option><option value="everyday">Everyday</option></select></div><button id="jCreate" style="${pbtn}margin-top:8px;width:100%;">Save Journey</button></div>
    <div class="card" style="${cs}"><strong>Journeys (${state.journeys.length})</strong>${state.journeys.map(j=>`<div class="item-row"><div><strong>${esc(j.title)}</strong><div class="muted">${esc(j.status)}</div></div><button class="btn btn-sm btn-danger" data-jdel="${j.id}">Delete</button></div>`).join("")}</div>`;
  } else if (state.tab === "docs") {
    html = `<div class="card" style="${cs}"><strong>Add Document</strong><div class="grid2" style="margin-top:8px;"><input id="dTitle" class="input" placeholder="Document name" /><select id="dStatus"><option>Required</option><option>Added</option><option>Missing</option></select></div><button id="dCreate" style="${pbtn}margin-top:8px;width:100%;">Save Document</button></div>
    <div class="card" style="${cs}"><strong>Documents (${state.documents.length})</strong>${state.documents.map(d=>`<div class="item-row"><div><strong>${esc(d.title)}</strong><div class="muted">${esc(d.status)}</div></div><button class="btn btn-sm btn-danger" data-ddel="${d.id}">Delete</button></div>`).join("")}</div>`;
  } else if (state.tab === "reminders") {
    html = `<div class="card" style="${cs}"><strong>Create Reminder</strong><div class="grid2" style="margin-top:8px;"><input id="rTitle" class="input" placeholder="Title" /><input id="rDue" class="input" type="datetime-local" value="2026-12-30T09:00" /></div><button id="rCreate" style="${pbtn}margin-top:8px;width:100%;">Save Reminder</button></div>
    <div class="card" style="${cs}"><strong>Reminders (${state.reminders.length})</strong>${state.reminders.map(r=>`<div class="item-row"><div><strong>${esc(r.title)}</strong><div class="muted">${esc(r.status)}</div></div><div class="row">${r.status==="pending"?`<button class="btn btn-sm" data-rdone="${r.id}">Done</button>`:""}<button class="btn btn-sm btn-danger" data-rdel="${r.id}">Delete</button></div></div>`).join("")}</div>`;
  } else if (state.tab === "ask") {
    html = `<div class="card" style="${cs}"><strong>Ask CivicSense</strong><textarea id="cMsg" rows="3" style="margin-top:8px;" placeholder="Ask in EN / हिन्दी / ગુજરાતી..."></textarea><button id="cSend" style="${pbtn}margin-top:8px;width:100%;">Send</button></div>
    ${state.lastAi ? `<div class="card" style="${cs}"><div>${esc(state.lastAi.summary)}</div><div class="muted" style="margin-top:6px;">${esc(state.lastAi.safety_note)}</div></div>` : ""}`;
  } else {
    html = `<div class="card" style="${cs}"><strong>Approved Sources (${state.sources.length})</strong>${state.sources.map(s=>`<div class="item-row"><div><strong>${esc(s.source_id)}</strong> — ${esc(s.title)}<div class="muted">${esc(s.freshness)}</div></div></div>`).join("")}</div>`;
  }
  $("awBody").innerHTML = html;

  if ($("jCreate")) $("jCreate").onclick = async () => { await api("/api/v1/journeys", { method:"POST", body: JSON.stringify({ title:$("jTitle").value.trim()||"New Journey", sector:$("jSector").value, service_code:"GUIDED" }) }); toast("Saved"); refreshAll(); };
  document.querySelectorAll("[data-jdel]").forEach(b => b.onclick = async () => { await api(`/api/v1/journeys/${b.dataset.jdel}`, { method:"DELETE" }); refreshAll(); });
  if ($("dCreate")) $("dCreate").onclick = async () => { await api("/api/v1/documents", { method:"POST", body: JSON.stringify({ title:$("dTitle").value.trim()||"Document", status:$("dStatus").value }) }); toast("Saved"); refreshAll(); };
  document.querySelectorAll("[data-ddel]").forEach(b => b.onclick = async () => { await api(`/api/v1/documents/${b.dataset.ddel}`, { method:"DELETE" }); refreshAll(); });
  if ($("rCreate")) $("rCreate").onclick = async () => { await api("/api/v1/reminders", { method:"POST", body: JSON.stringify({ title:$("rTitle").value.trim()||"Reminder", due_at:$("rDue").value }) }); toast("Saved"); refreshAll(); };
  document.querySelectorAll("[data-rdone]").forEach(b => b.onclick = async () => { await api(`/api/v1/reminders/${b.dataset.rdone}/complete`, { method:"POST" }); refreshAll(); });
  document.querySelectorAll("[data-rdel]").forEach(b => b.onclick = async () => { await api(`/api/v1/reminders/${b.dataset.rdel}`, { method:"DELETE" }); refreshAll(); });
  if ($("cSend")) $("cSend").onclick = async () => { const o = await api("/api/v1/communication/send", { method:"POST", body: JSON.stringify({ message:$("cMsg").value.trim()||"help", session_id:state.sessionId }) }); state.sessionId = o.session_id; state.lastAi = o.response; render(); };

  const nav = $("awNav"); nav.style.background = p.card; nav.style.borderTop = `${bw} solid ${p.border}`;
  nav.innerHTML = [["home","Home"],["journeys","Journeys"],["docs","Docs"],["reminders","Alerts"],["ask","Ask AI"],["evidence","Sources"]]
    .map(([id,l]) => `<button data-tab="${id}" style="background:${state.tab===id?"rgba(18,169,154,0.16)":"transparent"};color:${state.tab===id?p.primary:p.text};">${l}</button>`).join("");
  nav.querySelectorAll("[data-tab]").forEach(b => b.onclick = () => { state.tab = b.dataset.tab; render(); });
}

document.querySelectorAll("[data-exp]").forEach(b => b.onclick = () => savePref({ experience_theme: b.dataset.exp }));
document.querySelectorAll("[data-lang]").forEach(b => b.onclick = () => savePref({ language: b.dataset.lang }));
document.querySelectorAll("[data-surf]").forEach(b => b.onclick = () => savePref({ surface_mode: b.dataset.surf }));
$("toggleDark").onclick = () => savePref({ appearance: state.prefs.appearance === "dark" ? "light" : "dark" });
$("toggleMotion").onclick = () => savePref({ reduced_motion: !state.prefs.reduced_motion });

runStartup();
</script>
</body>
</html>
"""

API_EXPLORER_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>CivicSense Access — Live API Explorer</title>
<style>
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #F1F5F9; color: #0F172A; padding: 24px 16px; }
  .wrap { max-width: 960px; margin: 0 auto; }
  .top { background: #FFFFFF; border: 1px solid rgba(22,52,91,0.14); border-radius: 16px; padding: 18px 20px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; }
  .route { background: #FFFFFF; border: 1px solid rgba(22,52,91,0.14); border-radius: 14px; padding: 12px 16px; margin-bottom: 10px; }
  .method { display: inline-block; min-width: 62px; text-align: center; font-weight: 800; font-size: 12px; padding: 4px 8px; border-radius: 8px; color: #FFFFFF; margin-right: 8px; }
  .GET { background: #12A99A; } .POST { background: #2B8FD7; } .PUT { background: #7E6BA6; } .PATCH { background: #D97706; } .DELETE { background: #ED514B; }
  a.btn { text-decoration: none; background: #18345B; color: #FFFFFF; padding: 10px 14px; border-radius: 10px; font-weight: 600; font-size: 13px; }
  button.try { float: right; border: 1px solid rgba(22,52,91,0.2); background: #F8FAFC; border-radius: 8px; padding: 4px 10px; cursor: pointer; font-weight: 600; font-size: 12px; }
  pre { background: #0F172A; color: #E2E8F0; padding: 12px; border-radius: 10px; overflow-x: auto; font-size: 12px; margin: 10px 0 0; }
</style>
</head>
<body>
  <div class="wrap">
    <div class="top">
      <div><h1 style="margin:0; font-size:20px;">CivicSense Access — API Explorer</h1><div style="font-size:13px; color:#475569;">Zero-CDN explorer reading live <code>/openapi.json</code></div></div>
      <a class="btn" href="/">← Open Live App</a>
    </div>
    <div id="routes">Loading endpoints...</div>
  </div>
<script>
fetch("/openapi.json").then(r => r.json()).then(spec => {
  const el = document.getElementById("routes");
  const blocks = [];
  for (const [path, methods] of Object.entries(spec.paths || {})) {
    for (const [m, info] of Object.entries(methods)) {
      const M = m.toUpperCase();
      const id = "out_" + Math.random().toString(36).slice(2, 9);
      blocks.push(`<div class="route">${M==="GET"&&!path.includes("{")?`<button class="try" data-path="${path}" data-out="${id}">Try GET</button>`:""}<span class="method ${M}">${M}</span><strong style="font-family:monospace;">${path}</strong><div style="font-size:12px;color:#475569;margin-top:4px;">${info.summary||""}</div><pre id="${id}" style="display:none;"></pre></div>`);
    }
  }
  el.innerHTML = blocks.join("");
  el.querySelectorAll(".try").forEach(btn => btn.onclick = async () => {
    const out = document.getElementById(btn.dataset.out); out.style.display = "block"; out.textContent = "Loading...";
    out.textContent = JSON.stringify(await (await fetch(btn.dataset.path)).json(), null, 2);
  });
});
</script>
</body>
</html>
"""
