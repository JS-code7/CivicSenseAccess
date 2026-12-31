"""Modular zero-CDN CivicSense Access web application (/) and API Explorer (/docs).

Static assets are served from /static/ (civicsense.css, api.js, app.js, and the
local community illustration). Every action connects directly to FastAPI endpoints.
"""

LIVE_APP_HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="everyday_life" data-appearance="light" data-surface="adaptive_glass" data-density="comfortable">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="theme-color" content="#18345B" />
  <meta name="description" content="CivicSense Access — inclusive, AI-assisted citizen assistance across accessibility, multilingual communication, government guidance, health coordination, documents, and everyday life." />
  <title>CivicSense Access — Inclusive Citizen Assistance</title>
  <link rel="stylesheet" href="/static/css/civicsense.css" />
</head>
<body>
  <a href="#mainContent" class="skip-link">Skip to main content</a>

  <!-- 1. SPLASH / REAL STARTUP READINESS -->
  <section id="splashView" class="splash-view" aria-live="polite" aria-label="Loading CivicSense Access">
    <div class="splash-card">
      <div class="brand-lockup">
        <div class="brand-mark" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
        </div>
        <span style="font-size:1.6rem;font-weight:800;">CivicSense <span style="color:#FFCF43;">Access</span></span>
      </div>
      <img class="splash-img" src="/static/civic-community-illustration.webp" alt="Diverse community supported by CivicSense Access" />
      <h1 style="font-size:1.65rem;margin-bottom:8px;">Technology should adapt to people.</h1>
      <p id="splashStatus" style="margin:0;color:#E5F0F8;font-size:0.92rem;">Checking backend readiness and database status…</p>
      <div class="progress-track" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="splashTrack">
        <div id="splashBar" class="progress-fill"></div>
      </div>
      <div class="row-between">
        <span id="splashPct" style="font-weight:700;color:#FFF0BB;">0%</span>
        <span style="font-size:0.8rem;color:#CBD5E1;">Six intelligent engines • Three experiences</span>
        <button id="skipSplash" class="btn btn-sm" type="button" style="background:rgba(255,255,255,0.16);color:#FFF;border-color:rgba(255,255,255,0.45);">Continue</button>
      </div>
    </div>
  </section>

  <!-- 2. SIGN-IN / REGISTER / GUEST PREVIEW -->
  <section id="authView" class="auth-view" aria-label="Account sign in">
    <div class="auth-grid">
      <div>
        <div class="brand-lockup" style="margin-bottom:14px;">
          <div class="brand-mark" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
          </div>
          <span style="font-size:1.35rem;font-weight:800;">CivicSense <span style="color:var(--cs-red);">Access</span></span>
        </div>
        <img class="auth-hero-img" src="/static/civic-community-illustration.webp" alt="Inclusive community and helpful assistant illustration" />
        <p class="muted" style="margin:12px 0 0;">
          Protected by <strong>Argon2id</strong> password hashing, rotated refresh sessions, and strict server-side profile isolation.
        </p>
        <div class="auth-pillars">
          <span class="pill pill-teal">BhashaBridge</span>
          <span class="pill pill-blue">Need2Path</span>
          <span class="pill">EvidenceLock</span>
          <span class="pill pill-warn">DocSense</span>
          <span class="pill pill-teal">AccessCore</span>
          <span class="pill pill-blue">CivicPulse</span>
        </div>
      </div>

      <div>
        <h2 id="authHeading" style="font-size:1.65rem;margin-bottom:8px;">Welcome back</h2>
        <div id="authMsg" class="notice" role="status" aria-live="polite" style="margin-bottom:12px;">Sign in to access your private CivicSense space.</div>

        <form id="authForm" class="stack" novalidate>
          <div id="nameWrap" style="display:none;">
            <label class="field-label" for="authName">Full name</label>
            <input id="authName" class="input" type="text" autocomplete="name" placeholder="Your name" />
          </div>
          <div>
            <label class="field-label" for="authEmail">Email address</label>
            <input id="authEmail" class="input" type="email" autocomplete="email" placeholder="you@example.com" required />
          </div>
          <div>
            <label class="field-label" for="authPass">Password (at least 8 characters)</label>
            <input id="authPass" class="input" type="password" autocomplete="current-password" placeholder="••••••••" minlength="8" required />
          </div>
          <div class="row-between">
            <label style="font-size:0.84rem;display:flex;align-items:center;gap:6px;cursor:pointer;">
              <input type="checkbox" id="authRemember" /> Remember this device
            </label>
            <button id="togglePw" class="btn btn-ghost btn-sm" type="button">Show password</button>
          </div>
          <button id="authSubmit" class="btn btn-yellow btn-block" type="submit">Sign in securely →</button>
        </form>

        <div style="height:8px;"></div>
        <button id="guestBtn" class="btn btn-block" type="button">Explore as guest (Restricted demo scope)</button>

        <div class="row-between" style="margin-top:10px;">
          <button id="forgotBtn" class="btn btn-ghost btn-sm" type="button">Forgot password?</button>
          <button id="modeToggleBtn" class="btn btn-ghost btn-sm" type="button">Create account</button>
        </div>
        <div class="row-between" style="margin-top:10px;padding-top:10px;border-top:1px solid var(--border);">
          <a href="/docs" class="tiny" style="font-weight:700;text-decoration:none;">Live API Explorer (/docs)</a>
          <span id="authEnvChip" class="pill">Checking DB…</span>
        </div>
      </div>
    </div>
  </section>

  <!-- 3. MAIN APPLICATION SHELL -->
  <div id="mainApp" class="app-shell">
    <!-- Desktop Sidebar -->
    <aside class="sidebar" aria-label="Primary navigation">
      <div class="brand-lockup" style="padding:0 6px;">
        <div class="brand-mark" style="width:36px;height:36px;border-radius:11px;" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
        </div>
        <div>
          <div style="font-size:1.05rem;font-weight:800;line-height:1.1;">CivicSense</div>
          <div style="font-size:0.7rem;color:#FFCF43;font-weight:700;letter-spacing:0.06em;">ACCESS</div>
        </div>
      </div>
      <nav id="desktopNav" class="stack" style="gap:3px;"></nav>
      <div style="margin-top:auto;padding-top:12px;border-top:1px solid rgba(255,255,255,0.16);" class="stack">
        <button class="btn btn-danger btn-sm btn-block" type="button" data-action="emergency">Emergency (112)</button>
        <div id="sidebarMeta" style="font-size:0.72rem;color:var(--sidebar-muted);padding:0 4px;"></div>
      </div>
    </aside>

    <!-- Mobile Top Bar -->
    <div class="mobile-bar">
      <button id="menuOpenBtn" class="btn btn-sm" type="button" aria-label="Open navigation menu" style="background:rgba(255,255,255,0.14);color:#FFF;border-color:rgba(255,255,255,0.3);">☰ Menu</button>
      <strong style="font-size:1rem;">CivicSense <span style="color:#FFCF43;">Access</span></strong>
      <button class="btn btn-danger btn-sm" type="button" data-action="emergency" aria-label="Emergency assistance 112">112</button>
    </div>

    <!-- Mobile Drawer -->
    <div id="mobileDrawer" class="mobile-drawer" role="dialog" aria-modal="true" aria-label="Navigation menu">
      <div class="mobile-drawer-panel">
        <div class="row-between">
          <strong>CivicSense Access</strong>
          <button id="menuCloseBtn" class="btn btn-sm" type="button" aria-label="Close navigation menu" style="background:rgba(255,255,255,0.14);color:#FFF;border-color:rgba(255,255,255,0.3);">✕</button>
        </div>
        <nav id="mobileDrawerNav" class="stack" style="gap:4px;"></nav>
      </div>
    </div>

    <!-- Workspace -->
    <div class="workspace">
      <header class="topbar">
        <div>
          <h1 id="topbarTitle" class="page-title" style="font-size:1.18rem;">Home Dashboard</h1>
          <div id="topbarSub" class="tiny">Loading…</div>
        </div>
        <div class="row">
          <label for="quickLang" class="sr-only">Language</label>
          <select id="quickLang" class="input" style="width:auto;min-height:38px;padding:4px 10px;font-size:0.82rem;">
            <option value="en">EN</option>
            <option value="hi">हिन्दी</option>
            <option value="gu">ગુજરાતી</option>
          </select>
          <label for="quickTheme" class="sr-only">Experience Theme</label>
          <select id="quickTheme" class="input" style="width:auto;min-height:38px;padding:4px 10px;font-size:0.82rem;">
            <option value="everyday_life">Everyday Life</option>
            <option value="kids_play">Kids Play</option>
            <option value="wonderland">Wonderland</option>
          </select>
          <button id="signOutBtn" class="btn btn-sm" type="button">Sign out</button>
        </div>
      </header>

      <main id="mainContent" class="main-content" tabindex="-1"></main>
    </div>

    <!-- Mobile Bottom Bar -->
    <nav id="mobileBottomNav" class="mobile-bottom-nav" aria-label="Quick navigation"></nav>
  </div>

  <!-- Reusable Accessible Modal -->
  <div id="modalBackdrop" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <div class="modal-card">
      <div class="row-between" style="margin-bottom:12px;">
        <h2 id="modalTitle" class="section-title">Dialog</h2>
        <button id="modalCloseBtn" class="btn btn-sm" type="button" aria-label="Close dialog">✕</button>
      </div>
      <div id="modalBody"></div>
    </div>
  </div>

  <div id="toast" class="toast" role="status" aria-live="polite"></div>

  <script src="/static/js/api.js"></script>
  <script src="/static/js/app.js"></script>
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
  body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #F1F5F9; color: #18345B; padding: 24px 16px; }
  .wrap { max-width: 980px; margin: 0 auto; }
  .top { background: #FFFDF9; border: 1px solid rgba(24,52,91,0.14); border-radius: 16px; padding: 18px 20px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; }
  .route { background: #FFFDF9; border: 1px solid rgba(24,52,91,0.14); border-radius: 14px; padding: 12px 16px; margin-bottom: 10px; }
  .method { display: inline-block; min-width: 64px; text-align: center; font-weight: 800; font-size: 12px; padding: 4px 8px; border-radius: 8px; color: #FFFFFF; margin-right: 8px; }
  .GET { background: #12A99A; } .POST { background: #2B8FD7; } .PUT { background: #6D5B97; } .PATCH { background: #D97706; } .DELETE { background: #D93832; }
  a.btn { text-decoration: none; background: #18345B; color: #FFFFFF; padding: 10px 14px; border-radius: 10px; font-weight: 600; font-size: 13px; }
  button.try { float: right; border: 1px solid rgba(24,52,91,0.2); background: #F8FAFC; border-radius: 8px; padding: 4px 10px; cursor: pointer; font-weight: 600; font-size: 12px; color: #18345B; }
  pre { background: #0F172A; color: #E2E8F0; padding: 12px; border-radius: 10px; overflow-x: auto; font-size: 12px; margin: 10px 0 0; }
</style>
</head>
<body>
  <div class="wrap">
    <div class="top">
      <div>
        <h1 style="margin:0; font-size:20px;">CivicSense Access — API Explorer</h1>
        <div style="font-size:13px; color:#52637A;">Zero-CDN explorer reading live <code>/openapi.json</code></div>
      </div>
      <a class="btn" href="/">← Open Live App</a>
    </div>
    <div id="routes">Loading endpoints…</div>
  </div>
<script>
fetch("/openapi.json").then(r => r.json()).then(spec => {
  const el = document.getElementById("routes");
  const blocks = [];
  for (const [path, methods] of Object.entries(spec.paths || {})) {
    for (const [m, info] of Object.entries(methods)) {
      const M = m.toUpperCase();
      const id = "out_" + Math.random().toString(36).slice(2, 9);
      const safePath = path.replace(/"/g, "&quot;");
      blocks.push(`<div class="route">${M==="GET"&&!path.includes("{")?`<button class="try" data-path="${safePath}" data-out="${id}">Try GET</button>`:""}<span class="method ${M}">${M}</span><strong style="font-family:monospace;">${safePath}</strong><div style="font-size:12px;color:#52637A;margin-top:4px;">${info.summary||""}</div><pre id="${id}" style="display:none;"></pre></div>`);
    }
  }
  el.innerHTML = blocks.join("");
  el.querySelectorAll(".try").forEach(btn => btn.onclick = async () => {
    const out = document.getElementById(btn.dataset.out);
    out.style.display = "block";
    out.textContent = "Loading…";
    try {
      const res = await fetch(btn.dataset.path);
      out.textContent = JSON.stringify(await res.json(), null, 2);
    } catch (e) {
      out.textContent = "Error: " + e.message;
    }
  });
});
</script>
</body>
</html>
"""
