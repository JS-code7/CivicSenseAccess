"""CivicSense Access v7.0 — Editorial, Cinematic & Accessible Web UI shell.

Modular static assets served from /static/ on the same FastAPI origin:
  css/tokens.css, css/layout.css, css/motion.css
  js/icons.js, js/motion.js, js/api.js, js/app.js
"""

LIVE_APP_HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="everyday_life" data-appearance="light" data-surface="adaptive_glass" data-density="comfortable" data-motion="full">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="theme-color" content="#11243E" />
  <meta name="description" content="CivicSense Access — inclusive, AI-assisted citizen assistance across accessibility, multilingual communication, government guidance, health coordination, documents, and everyday life." />
  <title>CivicSense Access — Inclusive Citizen Assistance</title>
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='18' fill='%23FFCF43'/%3E%3Cpolyline points='18 34 28 44 46 22' fill='none' stroke='%2318345B' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E" />
  <link rel="stylesheet" href="/static/css/tokens.css" />
  <link rel="stylesheet" href="/static/css/layout.css" />
  <link rel="stylesheet" href="/static/css/landing.css" />
  <link rel="stylesheet" href="/static/css/motion.css" />
</head>
<body>
  <a href="#mainContent" class="skip-link">Skip to main content</a>
  <div id="scrollProgress" class="scroll-progress" aria-hidden="true"></div>

  <!-- SVG Turbulence Filter for Signature Page-Burning / Paper-Dissolve Transition -->
  <svg width="0" height="0" style="position:absolute;pointer-events:none;" aria-hidden="true">
    <defs>
      <filter id="csBurnTurbulence" x="-10%" y="-10%" width="120%" height="120%">
        <feTurbulence type="fractalNoise" baseFrequency="0.022 0.055" numOctaves="3" seed="7" result="noise" />
        <feDisplacementMap in="SourceGraphic" in2="noise" scale="34" xChannelSelector="R" yChannelSelector="G" />
      </filter>
    </defs>
  </svg>

  <!-- Signature Page-Burning Transition Overlay -->
  <div id="pageBurnLayer" class="page-burn-layer" aria-hidden="true">
    <div class="page-burn-sheet"></div>
    <canvas id="pageBurnEmbers" class="page-burn-embers"></canvas>
  </div>

  <!-- 1. CINEMATIC SPLASH PRELOADER (Real startup checks) -->
  <section id="splashView" class="splash-view" aria-live="polite" aria-label="Loading CivicSense Access">
    <div class="splash-aurora" aria-hidden="true"></div>
    <div class="splash-inner">
      <div class="brand-lockup">
        <div class="brand-mark brand-mark-lg float-slow" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
        </div>
        <div style="text-align:left;">
          <div style="font-size:1.6rem;font-weight:800;letter-spacing:-0.02em;">CivicSense <span style="color:#FFCF43;">Access</span></div>
          <div style="font-size:0.74rem;color:rgba(229,240,248,0.72);letter-spacing:0.12em;text-transform:uppercase;font-weight:700;">Six Engines • Three Worlds</div>
        </div>
      </div>

      <div class="splash-art-frame float-slow">
        <img src="/static/civic-community-illustration.webp" alt="Diverse community supported by CivicSense Access" />
      </div>

      <h1 class="splash-title">Technology should adapt to people.</h1>
      <p id="splashStatus" class="splash-sub">Checking backend readiness and database status…</p>

      <div class="splash-bar-wrap">
        <div class="progress-track" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="splashTrack">
          <div id="splashBar" class="progress-fill"></div>
        </div>
        <div class="row-between">
          <span id="splashPct" style="font-weight:800;color:#FFE38A;font-size:0.84rem;font-variant-numeric:tabular-nums;">0%</span>
          <button id="skipSplash" class="btn btn-sm" type="button" style="background:rgba(255,255,255,0.14);color:#FFF;border-color:rgba(255,255,255,0.34);">Continue</button>
        </div>
      </div>
    </div>
  </section>

  <!-- 1B. PUBLIC EDITORIAL LANDING PAGE (Apple / Linear / Stripe / Vercel inspired) -->
  <section id="landingView" class="landing-view" aria-label="CivicSense Access overview">
    <nav class="ln-nav" aria-label="Landing navigation">
      <div class="brand-lockup">
        <div class="brand-mark" style="width:36px;height:36px;border-radius:11px;" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
        </div>
        <span style="font-size:1.08rem;font-weight:800;letter-spacing:-0.02em;">CivicSense <span style="color:var(--cs-teal);">Access</span></span>
      </div>
      <div class="ln-links">
        <a href="#ln-engines">Six Engines</a>
        <a href="#ln-story">How It Works</a>
        <a href="#ln-worlds">Three Worlds</a>
        <a href="/docs">API Explorer</a>
      </div>
      <div class="row" style="gap:6px;">
        <button id="lnBurnDemo" class="btn btn-sm btn-ghost" type="button" title="Preview signature page-burning transition">Preview Effect</button>
        <button id="lnSignInTop" class="btn btn-sm" type="button">Sign in</button>
        <button id="lnGuestTop" class="btn btn-sm btn-primary" type="button">Launch Demo</button>
      </div>
    </nav>

    <div class="ln-hero">
      <div class="ln-hero-aurora" aria-hidden="true"></div>
      <div class="ln-container ln-hero-inner">
        <span class="ln-eyebrow"><span class="ln-eyebrow-dot"></span>Inclusive AI-assisted citizen platform • Six engines</span>
        <h1 class="ln-h1">Technology that adapts <span class="accent-grad">to people</span>.</h1>
        <p class="ln-lead">Accessibility, multilingual communication, guided government checklists, health coordination, document readiness, and calm everyday reminders — unified in one privacy-first web and native Android experience.</p>
        <div class="ln-cta-row">
          <button id="lnLaunchGuest" class="btn btn-yellow magnetic" type="button">Try Live Demo →</button>
          <button id="lnOpenAuth" class="btn btn-primary" type="button">Sign in / Create Account</button>
          <a href="https://drive.google.com/uc?export=download&amp;id=10t_RwAx_fxMUqFa6BU93BDVSIZqZbln_" target="_blank" rel="noopener" class="btn">Download Android APK</a>
        </div>

        <div class="ln-stage tilt-card">
          <div class="ln-stage-window">
            <div class="ln-stage-art parallax-layer">
              <img src="/static/civic-community-illustration.webp" alt="CivicSense inclusive community illustration" />
            </div>
            <div class="ln-stage-side">
              <span class="section-eyebrow">Live Architecture</span>
              <h2 style="font-size:1.35rem;">One shared backend. Native everywhere.</h2>
              <p class="muted" style="margin:0;">FastAPI + Argon2id auth + PostgreSQL-ready persistence synced across our accessible web app and native Qt 6.12 Android client.</p>
              <div class="ln-mini-kpi-grid">
                <div class="ln-mini-kpi"><strong>6</strong><span>Intelligent Engines</span></div>
                <div class="ln-mini-kpi"><strong>3</strong><span>Experience Worlds</span></div>
                <div class="ln-mini-kpi"><strong>EN·HI·GU</strong><span>Multilingual Core</span></div>
                <div class="ln-mini-kpi"><strong>WCAG 2.2</strong><span>Accessibility Focus</span></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="ln-trust">
      <div class="ln-container ln-trust-row">
        <span>Argon2id Auth</span>
        <span>Server-Side Profile Isolation</span>
        <span>Grounded EvidenceLock</span>
        <span>Native Qt 6.12 / QML Android</span>
        <span>Zero Fabricated Claims</span>
      </div>
    </div>

    <section id="ln-engines" class="ln-section">
      <div class="ln-container">
        <div class="ln-sec-head reveal">
          <span class="section-eyebrow">Modular Intelligence</span>
          <h2>Six coordinated engines. Zero clutter.</h2>
          <p>Every workflow routes through deterministic guardrails and explicit user confirmation.</p>
        </div>
        <div class="ln-bento">
          <article class="ln-bento-card ln-bento-wide tilt-card reveal">
            <div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><path d="M12 3l1.9 5.8a2 2 0 0 0 1.3 1.3L21 12l-5.8 1.9a2 2 0 0 0-1.3 1.3L12 21l-1.9-5.8a2 2 0 0 0-1.3-1.3L3 12l5.8-1.9a2 2 0 0 0 1.3-1.3Z"/></svg></div>
            <h3>01. BhashaBridge — Language & Communication</h3>
            <p>English, हिन्दी, and ગુજરાતી script detection, editable transcripts, consent-gated conversation history, and honest provider readiness alongside grounded DemoProvider fallback.</p>
            <div class="row" style="margin-top:auto;"><span class="pill pill-teal">EN · HI · GU</span><span class="pill">Grounded AI</span><span class="pill">Voice Ready</span></div>
          </article>
          <article class="ln-bento-card tilt-card reveal reveal-d1">
            <div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><line x1="3" y1="21" x2="21" y2="21"/><path d="M5 21V9l7-5 7 5v12"/></svg></div>
            <h3>02. Need2Path</h3>
            <p>Structured intent workflows with guided steps, pause/resume timelines, and per-profile duplicate-submission protection.</p>
          </article>
          <article class="ln-bento-card tilt-card reveal">
            <div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><polyline points="9 12 11 14 15 10"/></svg></div>
            <h3>03. EvidenceLock</h3>
            <p>Approved source registry with version dates, freshness tags, issue reporting, and explicit demo-vs-official separation.</p>
          </article>
          <article class="ln-bento-card tilt-card reveal reveal-d1">
            <div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><polyline points="14 2 14 8 20 8"/></svg></div>
            <h3>04. DocSense</h3>
            <p>Document metadata checklists, expiry alerts, missing-item breakdown, and live DB readiness rings.</p>
          </article>
          <article class="ln-bento-card tilt-card reveal reveal-d2">
            <div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><circle cx="12" cy="5" r="2"/><path d="M5 9h14M12 9v5l-3 7M12 14l3 7"/></svg></div>
            <h3>05. AccessCore</h3>
            <p>Font scaling, high contrast, reduced motion/transparency, simple language, and multilingual AAC phrase board.</p>
          </article>
          <article class="ln-bento-card ln-bento-wide tilt-card reveal">
            <div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg></div>
            <h3>06. CivicPulse — Calm Reminders & Inbox</h3>
            <p>Transactional reminder completion, recurring schedules, quiet hours, unread counters, and archive controls — honestly scoped to persistent in-app notifications.</p>
          </article>
        </div>
      </div>
    </section>

    <section id="ln-story" class="ln-section" style="padding-top:16px;">
      <div class="ln-container">
        <div class="ln-sec-head reveal">
          <span class="section-eyebrow">Interactive Walkthrough</span>
          <h2>From question to calm action in three steps.</h2>
        </div>
        <div class="ln-story">
          <div class="ln-story-steps">
            <button type="button" class="ln-story-step active" data-story="0"><strong>1. Ask in your language</strong><span>Type or speak in EN, हिन्दी, or ગુજરાતી. Review your editable transcript before sending.</span></button>
            <button type="button" class="ln-story-step" data-story="1"><strong>2. Grounded plan & evidence</strong><span>Need2Path structures steps while EvidenceLock attaches clearly labelled source cards.</span></button>
            <button type="button" class="ln-story-step" data-story="2"><strong>3. Track, confirm & stay accessible</strong><span>Save documents, complete reminders, use AAC speech tiles, or dial 112 with explicit confirmation.</span></button>
          </div>
          <div id="lnStoryPanel" class="ln-story-panel">
            <span class="pill" style="align-self:flex-start;background:rgba(255,207,67,0.2);color:#FFE38A;border-color:rgba(255,207,67,0.4);">Step 01 • BhashaBridge</span>
            <h3>Speak naturally. Always stay in control.</h3>
            <p>Automatic script detection switches between English, Hindi, and Gujarati instantly — with honest provider status and a consent toggle for saving history.</p>
            <button type="button" class="btn btn-yellow" style="align-self:flex-start;" id="lnStoryCta">Open Live Workspace →</button>
          </div>
        </div>
      </div>
    </section>

    <section id="ln-worlds" class="ln-section" style="padding-top:16px;">
      <div class="ln-container" style="text-align:center;">
        <div class="ln-sec-head reveal" style="margin:0 auto 24px;">
          <span class="section-eyebrow">Live Theme Morph</span>
          <h2>One platform. Three distinct visual worlds.</h2>
          <p>Tap a world below to transform this entire landing page live — complete with our signature page-burning dissolve.</p>
        </div>
        <div class="ln-world-pills">
          <button type="button" class="ln-world-pill active" data-ln-theme="everyday_life">Everyday Life</button>
          <button type="button" class="ln-world-pill" data-ln-theme="kids_play">Kids Play & Discover</button>
          <button type="button" class="ln-world-pill" data-ln-theme="wonderland">Wonderland</button>
        </div>
        <div style="margin-top:14px;">
          <button type="button" class="btn btn-sm" id="lnDarkToggle">Toggle Light / Dark Surface</button>
        </div>
      </div>
    </section>

    <section class="ln-section" style="padding-top:16px;">
      <div class="ln-container">
        <div class="ln-sec-head reveal" style="text-align:center;margin:0 auto 24px;">
          <span class="section-eyebrow">Trust & Clarity</span>
          <h2>Frequently asked questions.</h2>
        </div>
        <div class="ln-faq-list reveal">
          <details class="ln-faq-item">
            <summary>Does CivicSense Access submit official government applications?</summary>
            <p>No. Government pathways are currently clearly labelled demonstration preparation checklists (<code>DEMO-GOV-001</code>) that help citizens organize documents before visiting an authorised office or official portal.</p>
          </details>
          <details class="ln-faq-item">
            <summary>How is my personal data protected and separated?</summary>
            <p>Accounts use Argon2id password hashing, short-lived signed access tokens, and rotated hashed refresh sessions. Profile ownership is verified strictly server-side; changing request headers can never access another user's records.</p>
          </details>
          <details class="ln-faq-item">
            <summary>Are the web app and Android APK using the same architecture?</summary>
            <p>Yes. The Android APK is a genuine native C++20 / Qt 6.12 / QML application (not a WebView) built to connect over HTTPS to the same FastAPI backend, six engines, and three experience themes.</p>
          </details>
          <details class="ln-faq-item">
            <summary>Can I turn off the page-burning transition and animations?</summary>
            <p>Yes. Open Accessibility and set <strong>Cinematic Motion</strong> to <em>Full Experience</em>, <em>Balanced</em>, <em>Reduced</em>, or <em>Off</em>. OS reduced-motion preferences are respected automatically, and Emergency (112) always opens instantly.</p>
          </details>
        </div>
      </div>
    </section>

    <section class="ln-container" style="margin-top:12px;">
      <div class="ln-cta-band reveal">
        <h2>Ready to experience CivicSense Access?</h2>
        <p>Explore the live interactive demo immediately, sign in to your private workspace, or inspect the native Qt 6.12 Android build.</p>
        <div class="ln-cta-row">
          <button id="lnCtaGuest" class="btn btn-yellow magnetic" type="button">Explore Live Demo →</button>
          <button id="lnCtaAuth" class="btn" type="button" style="background:rgba(255,255,255,0.14);color:#FFF;border-color:rgba(255,255,255,0.34);">Sign in</button>
        </div>
      </div>
    </section>

    <footer class="ln-footer">
      <div class="ln-footer-inner">
        <span><strong>CivicSense Access</strong> — Technology should adapt to people.</span>
        <div class="ln-footer-links">
          <a href="/docs">API Explorer</a>
          <a href="/healthz">Health Check</a>
          <a href="https://github.com/JS-code7/CivicSenseAccess" target="_blank" rel="noopener">GitHub</a>
          <a href="https://drive.google.com/uc?export=download&amp;id=10t_RwAx_fxMUqFa6BU93BDVSIZqZbln_" target="_blank" rel="noopener">Android APK</a>
        </div>
      </div>
    </footer>
  </section>

  <!-- 2. SPLIT EDITORIAL AUTHENTICATION -->
  <section id="authView" class="auth-view" aria-label="Account sign in">
    <div class="auth-shell">
      <div class="auth-showcase">
        <div class="splash-aurora" aria-hidden="true"></div>
        <div style="position:relative;z-index:2;" class="brand-lockup">
          <div class="brand-mark" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
          </div>
          <span style="font-size:1.3rem;font-weight:800;color:#FFF;">CivicSense <span style="color:#FFCF43;">Access</span></span>
        </div>

        <img style="position:relative;z-index:2;" src="/static/civic-community-illustration.webp" alt="Inclusive community and helpful assistant illustration" />

        <div style="position:relative;z-index:2;" class="auth-showcase-copy">
          <h2>One calm space for services, health, documents, and voice.</h2>
          <p>Protected by Argon2id password hashing, rotated refresh sessions, and strict server-side profile isolation.</p>
          <div class="row" style="margin-top:14px;gap:6px;">
            <span class="pill" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.2);padding:3px 9px;font-size:0.69rem;">BhashaBridge</span>
            <span class="pill" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.2);padding:3px 9px;font-size:0.69rem;">Need2Path</span>
            <span class="pill" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.2);padding:3px 9px;font-size:0.69rem;">EvidenceLock</span>
            <span class="pill" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.2);padding:3px 9px;font-size:0.69rem;">DocSense</span>
            <span class="pill" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.2);padding:3px 9px;font-size:0.69rem;">AccessCore</span>
            <span class="pill" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.2);padding:3px 9px;font-size:0.69rem;">CivicPulse</span>
          </div>
        </div>
      </div>

      <div class="auth-form-pane">
        <div>
          <span class="section-eyebrow">Citizen Workspace</span>
          <h2 id="authHeading" style="font-size:1.75rem;margin-top:4px;">Welcome back</h2>
        </div>
        <div id="authMsg" class="notice" role="status" aria-live="polite">Sign in to access your private CivicSense space.</div>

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
            <label style="font-size:0.84rem;display:flex;align-items:center;gap:7px;cursor:pointer;">
              <input type="checkbox" id="authRemember" /> Remember this device
            </label>
            <button id="togglePw" class="btn btn-ghost btn-sm" type="button">Show password</button>
          </div>
          <button id="authSubmit" class="btn btn-yellow btn-block magnetic" type="submit">Sign in securely →</button>
        </form>

        <button id="guestBtn" class="btn btn-block" type="button">Explore as guest (Restricted demo scope)</button>

        <div class="row-between">
          <button id="forgotBtn" class="btn btn-ghost btn-sm" type="button">Forgot password?</button>
          <button id="modeToggleBtn" class="btn btn-ghost btn-sm" type="button">Create account</button>
        </div>

        <div class="row-between" style="padding-top:12px;border-top:1px solid var(--border-1);">
          <a href="/docs" class="tiny" style="font-weight:700;text-decoration:none;">Live API Explorer (/docs)</a>
          <span id="authEnvChip" class="pill">Checking DB…</span>
        </div>
      </div>
    </div>
  </section>

  <!-- 3. MAIN APPLICATION SHELL -->
  <div id="mainApp" class="app-shell">
    <!-- Collapsible Desktop Sidebar -->
    <aside class="sidebar" aria-label="Primary navigation">
      <div class="sidebar-head">
        <div class="brand-lockup" style="min-width:0;">
          <div class="brand-mark" style="width:36px;height:36px;border-radius:11px;" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
          </div>
          <div class="brand-text">
            <div style="font-size:1.02rem;font-weight:800;line-height:1.1;">CivicSense</div>
            <div style="font-size:0.65rem;color:#FFCF43;font-weight:800;letter-spacing:0.12em;">ACCESS</div>
          </div>
        </div>
        <button id="sidebarCollapseBtn" class="sidebar-collapse-btn" type="button" aria-label="Toggle sidebar width" title="Collapse sidebar">
          <svg class="icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><polyline points="15 18 9 12 15 6"/></svg>
        </button>
      </div>

      <nav id="desktopNav" class="stack-sm" style="gap:2px;"></nav>

      <div style="margin-top:auto;padding-top:12px;border-top:1px solid rgba(255,255,255,0.12);" class="stack-sm">
        <button class="btn btn-danger btn-sm btn-block" type="button" data-action="emergency">
          <span class="nav-label">Emergency (112)</span>
        </button>
        <div id="sidebarMeta" class="sidebar-foot-text" style="font-size:0.71rem;color:var(--sidebar-muted);padding:0 6px;line-height:1.4;"></div>
      </div>
    </aside>

    <!-- Mobile Compact Bar -->
    <div class="mobile-bar">
      <button id="menuOpenBtn" class="btn btn-sm" type="button" aria-label="Open navigation menu" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.24);padding:0 10px;">
        <svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
      </button>
      <strong style="font-size:0.98rem;letter-spacing:-0.01em;">CivicSense <span style="color:#FFCF43;">Access</span></strong>
      <button class="btn btn-danger btn-sm" type="button" data-action="emergency" aria-label="Emergency assistance 112" style="padding:0 10px;">112</button>
    </div>

    <!-- Mobile Navigation Drawer -->
    <div id="mobileDrawer" class="mobile-drawer" role="dialog" aria-modal="true" aria-label="Navigation menu">
      <div class="mobile-drawer-panel">
        <div class="row-between" style="padding-bottom:8px;border-bottom:1px solid rgba(255,255,255,0.12);">
          <strong>CivicSense Access</strong>
          <button id="menuCloseBtn" class="btn btn-sm" type="button" aria-label="Close menu" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.24);">✕</button>
        </div>
        <nav id="mobileDrawerNav" class="stack-sm" style="gap:2px;"></nav>
      </div>
    </div>

    <!-- Workspace -->
    <div class="workspace">
      <header class="topbar">
        <div>
          <div class="topbar-crumb"><span>CivicSense Access</span><span>/</span><span id="topbarCrumb">Core</span></div>
          <h1 id="topbarTitle" class="topbar-title">Home Dashboard</h1>
        </div>
        <div class="row">
          <button id="cmdOpenBtn" class="cmd-trigger" type="button" aria-label="Open quick command palette">
            <svg class="icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
            <span class="cmd-lbl">Quick jump</span>
            <kbd>Ctrl K</kbd>
          </button>
          <label for="quickLang" class="sr-only">Language</label>
          <select id="quickLang" class="input" style="width:auto;min-height:38px;padding:4px 10px;font-size:0.8rem;">
            <option value="en">EN</option>
            <option value="hi">हिन्दी</option>
            <option value="gu">ગુજરાતી</option>
          </select>
          <label for="quickTheme" class="sr-only">Experience Theme</label>
          <select id="quickTheme" class="input" style="width:auto;min-height:38px;padding:4px 10px;font-size:0.8rem;">
            <option value="everyday_life">Everyday Life</option>
            <option value="kids_play">Kids Play</option>
            <option value="wonderland">Wonderland</option>
          </select>
          <button id="signOutBtn" class="btn btn-sm" type="button">Sign out</button>
        </div>
      </header>

      <main id="mainContent" class="main-content" tabindex="-1"></main>
    </div>

    <!-- Floating Mobile Bottom Navigation -->
    <nav id="mobileBottomNav" class="mobile-bottom-nav" aria-label="Quick navigation"></nav>
  </div>

  <!-- Reusable Accessible Modal -->
  <div id="modalBackdrop" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <div class="modal-card">
      <div class="row-between" style="margin-bottom:14px;">
        <h2 id="modalTitle" class="section-title">Dialog</h2>
        <button id="modalCloseBtn" class="btn btn-sm" type="button" aria-label="Close dialog">✕</button>
      </div>
      <div id="modalBody"></div>
    </div>
  </div>

  <div id="toast" class="toast" role="status" aria-live="polite"></div>

  <script src="/static/js/icons.js"></script>
  <script src="/static/js/motion.js"></script>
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
<link rel="stylesheet" href="/static/css/tokens.css" />
<style>
  body { margin: 0; font-family: var(--font-sans); background: var(--bg-canvas); color: var(--text-1); padding: 28px 16px; }
  .wrap { max-width: 980px; margin: 0 auto; }
  .top { background: var(--surface-1); border: 1px solid var(--border-2); border-radius: var(--radius-lg); padding: 20px 24px; margin-bottom: 18px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; box-shadow: var(--shadow-sm); }
  .route { background: var(--surface-1); border: 1px solid var(--border-2); border-radius: var(--radius-md); padding: 14px 18px; margin-bottom: 10px; }
  .method { display: inline-block; min-width: 66px; text-align: center; font-weight: 800; font-size: 11px; padding: 4px 8px; border-radius: 999px; color: #FFFFFF; margin-right: 10px; letter-spacing: 0.04em; }
  .GET { background: #0D8C80; } .POST { background: #2B8FD7; } .PUT { background: #6A5796; } .PATCH { background: #D97706; } .DELETE { background: #D93832; }
  a.btn { text-decoration: none; background: #18345B; color: #FFFFFF; padding: 10px 16px; border-radius: 10px; font-weight: 700; font-size: 13px; }
  button.try { float: right; border: 1px solid var(--border-2); background: var(--surface-2); border-radius: 8px; padding: 5px 12px; cursor: pointer; font-weight: 700; font-size: 12px; color: var(--text-1); }
  pre { background: #0A172B; color: #E2E8F0; padding: 14px; border-radius: 12px; overflow-x: auto; font-size: 12px; margin: 12px 0 0; }
</style>
</head>
<body>
  <div class="wrap">
    <div class="top">
      <div>
        <h1 style="margin:0; font-size:22px; letter-spacing:-0.02em;">CivicSense Access — API Explorer</h1>
        <div style="font-size:13px; color:var(--text-2); margin-top:4px;">Zero-CDN explorer reading live <code>/openapi.json</code></div>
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
      blocks.push(`<div class="route">${M==="GET"&&!path.includes("{")?`<button class="try" data-path="${safePath}" data-out="${id}">Try GET</button>`:""}<span class="method ${M}">${M}</span><strong style="font-family:var(--font-mono);font-size:13px;">${safePath}</strong><div style="font-size:12px;color:var(--text-2);margin-top:5px;">${info.summary||""}</div><pre id="${id}" style="display:none;"></pre></div>`);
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
