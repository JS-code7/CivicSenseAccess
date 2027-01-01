"""CivicSense Access — Stripe × Linear Enterprise Web UI shell.

Modular self-hosted assets served from /static/ on the same FastAPI origin:
  css/tokens.css, css/layout.css, css/civicsense.css, css/landing.css, css/motion.css
  js/icons.js, js/motion.js, js/api.js, js/app.js
"""

LIVE_APP_HTML = r"""<!DOCTYPE html>
<html lang="en" data-theme="everyday_life" data-appearance="light" data-surface="adaptive_glass" data-density="comfortable" data-motion="full">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="theme-color" content="#F6F0E8" />
  <meta name="description" content="CivicSense Access — inclusive, AI-assisted citizen assistance across accessibility, multilingual communication, government guidance, health coordination, documents, and everyday life." />
  <title>CivicSense Access — Inclusive Citizen Assistance</title>
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%23D49B54'/%3E%3Cpolyline points='18 34 28 44 46 22' fill='none' stroke='%2327231F' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E" />
  <link rel="stylesheet" href="/static/css/tokens.css" />
  <link rel="stylesheet" href="/static/css/layout.css" />
  <link rel="stylesheet" href="/static/css/civicsense.css" />
  <link rel="stylesheet" href="/static/css/landing.css" />
  <link rel="stylesheet" href="/static/css/motion.css" />
</head>
<body>
  <a href="#mainContent" class="skip-link">Skip to main content</a>
  <div id="scrollProgress" class="scroll-progress" aria-hidden="true"></div>

  <!-- SVG Turbulence Filter for Signature Page-Burning Transition -->
  <svg width="0" height="0" style="position:absolute;pointer-events:none;" aria-hidden="true">
    <defs>
      <filter id="csBurnTurbulence" x="-10%" y="-10%" width="120%" height="120%">
        <feTurbulence type="fractalNoise" baseFrequency="0.022 0.055" numOctaves="3" seed="7" result="noise" />
        <feDisplacementMap in="SourceGraphic" in2="noise" scale="34" xChannelSelector="R" yChannelSelector="G" />
      </filter>
    </defs>
  </svg>

  <!-- Real-Time WebGL FBM Fire-Burning Transition Overlay + Canvas2D Particles -->
  <div id="pageBurnLayer" class="page-burn-layer" aria-hidden="true">
    <canvas id="pageBurnWebgl" class="page-burn-webgl"></canvas>
    <canvas id="pageBurnEmbers" class="page-burn-embers"></canvas>
  </div>

  <!-- Ambient Floating MynU Ceramic Elements (GPU transform only, paused when hidden) -->
  <div class="floating-ambient" aria-hidden="true">
    <div class="float-orb float-orb-1"></div>
    <div class="float-orb float-orb-2"></div>
    <div class="float-orb float-orb-3"></div>
  </div>

  <!-- 1. SPLASH PRELOADER (Real startup checks) -->
  <section id="splashView" class="splash-view" aria-live="polite" aria-label="Loading CivicSense Access">
    <div class="splash-aurora" aria-hidden="true"></div>
    <div class="splash-inner">
      <div class="brand-lockup">
        <div class="brand-mark brand-mark-lg float-slow" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
        </div>
        <div style="text-align:left;">
          <div style="font-size:1.5rem;font-weight:700;letter-spacing:-0.03em;font-family:var(--font-display);">CivicSense <span style="color:#D49B54;">Access</span></div>
          <div style="font-size:0.70rem;color:rgba(244,245,248,0.68);letter-spacing:0.12em;text-transform:uppercase;font-weight:600;">Six Engines · Three Worlds</div>
        </div>
      </div>
      <div class="splash-art-frame">
        <img src="/static/civic-community-illustration.webp" alt="Diverse community supported by CivicSense Access" />
      </div>
      <h1 class="splash-title">Technology should adapt to people.</h1>
      <p id="splashStatus" class="splash-sub">Checking backend readiness and database status…</p>
      <div class="splash-bar-wrap">
        <div class="progress-track" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" id="splashTrack">
          <div id="splashBar" class="progress-fill"></div>
        </div>
        <div class="row-between">
          <span id="splashPct" style="font-weight:700;color:#A5B4FC;font-size:0.82rem;font-variant-numeric:tabular-nums;">0%</span>
          <button id="skipSplash" class="btn btn-sm" type="button" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.28);">Continue</button>
        </div>
      </div>
    </div>
  </section>

  <!-- 1B. STRIPE × LINEAR PUBLIC LANDING PAGE -->
  <section id="landingView" class="landing-view" aria-label="CivicSense Access overview">
    <nav class="ln-nav" aria-label="Landing navigation">
      <div class="brand-lockup">
        <div class="brand-mark" aria-hidden="true">
          <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>
        </div>
        <span style="font-size:0.98rem;font-weight:700;letter-spacing:-0.025em;color:var(--tx-1);">CivicSense <span style="color:var(--primary);">Access</span></span>
      </div>
      <div class="ln-links">
        <a href="#ln-features">Product</a>
        <a href="#ln-engines">Six Engines</a>
        <a href="#ln-story">Workflow</a>
        <a href="#ln-worlds">Experiences</a>
      </div>
      <div class="row" style="gap:6px;">
        <button id="lnDarkToggleTop" class="btn btn-sm btn-ghost" type="button" aria-label="Toggle dark mode" title="Toggle light/dark mode">◐</button>
        <button id="lnBurnDemo" class="btn btn-sm btn-ghost" type="button" title="Preview page-burn transition">Effect</button>
        <button id="lnSignInTop" class="btn btn-sm" type="button">Sign in</button>
        <button id="lnGuestTop" class="btn btn-sm btn-primary" type="button">Launch Demo →</button>
      </div>
    </nav>

    <!-- Stripe Signature Slanted Mesh Hero (Asymmetric 52/48 Split + Layered Interactive DOM Composite) -->
    <div class="ln-hero">
      <div class="ln-hero-stripe-mesh" aria-hidden="true"></div>
      <div class="ln-container ln-hero-grid">
        <div class="ln-hero-copy">
          <span class="ln-eyebrow"><span class="ln-eyebrow-dot"></span>v7 · Six engines · Web + Native Qt 6.12 Android</span>
          <h1 class="ln-h1">Every citizen service. <span>One calm interface.</span></h1>
          <p class="ln-lead">Accessibility, multilingual communication, guided government checklists, health coordination, document readiness, and calm reminders — unified behind one privacy-first FastAPI backend.</p>
          <div class="ln-cta-row">
            <button id="lnLaunchGuest" class="btn btn-primary magnetic" type="button">Open Live Demo →</button>
            <button id="lnOpenAuth" class="btn" type="button">Sign in or register</button>
            <a href="https://drive.google.com/uc?export=download&amp;id=10t_RwAx_fxMUqFa6BU93BDVSIZqZbln_" target="_blank" rel="noopener" class="btn btn-ghost">Android APK ›</a>
          </div>
          <div class="tiny" style="display:flex;gap:14px;flex-wrap:wrap;margin-top:2px;">
            <span>Argon2id auth</span>
            <span>·</span>
            <span>Server-side isolation</span>
            <span>·</span>
            <span>Zero fake portal claims</span>
          </div>
        </div>

        <!-- Layered Interactive Live App Composite (Real HTML/CSS, zero stock PNGs) -->
        <div class="ln-composite parallax-layer">
          <div class="ln-frame-main">
            <div class="ln-fm-rail" aria-hidden="true">
              <div class="brand-mark" style="width:22px;height:22px;border-radius:6px;margin-bottom:6px;">
                <svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg>
              </div>
              <div class="ln-fm-pill active"></div>
              <div class="ln-fm-pill" style="width:70%;"></div>
              <div class="ln-fm-pill" style="width:60%;"></div>
              <div class="ln-fm-pill" style="width:76%;"></div>
              <div class="ln-fm-pill" style="width:52%;margin-top:auto;"></div>
            </div>
            <div class="ln-fm-body">
              <div class="ln-fm-head">
                <strong style="font-size:0.80rem;color:var(--tx-1);">CivicSense / Dashboard</strong>
                <span class="pill pill-teal" style="font-size:0.64rem;">Synced</span>
              </div>
              <div class="ln-fm-kpis">
                <div class="ln-fm-kpi"><strong>6</strong><span>Intelligent Engines</span></div>
                <div class="ln-fm-kpi"><strong>3</strong><span>Experience Worlds</span></div>
                <div class="ln-fm-kpi"><strong>EN·HI·GU</strong><span>Multilingual Core</span></div>
                <div class="ln-fm-kpi"><strong>WCAG 2.2</strong><span>Target Standard</span></div>
              </div>
              <div class="stack-sm" style="gap:5px;margin-top:2px;">
                <div class="row-between" style="font-size:0.70rem;color:var(--tx-3);"><span>Need2Path Readiness</span><strong style="font-family:var(--font-mono);color:var(--primary);">DEMO-GOV-001</strong></div>
                <div class="bar-track"><div class="bar-fill" style="width:67%;"></div></div>
              </div>
            </div>
          </div>

          <button type="button" id="lnFloatTask" class="ln-frame-float-task" title="Click to toggle sample checklist item">
            <span id="lnFloatTaskIcon" style="width:18px;height:18px;border-radius:50%;background:var(--cs-success);color:#FFF;display:inline-flex;align-items:center;justify-content:center;font-size:11px;flex-shrink:0;">✓</span>
            <span id="lnFloatTaskTxt" style="color:var(--tx-1);">Passport metadata ready</span>
          </button>

          <div class="ln-frame-float-ai">
            <div class="row-between">
              <span class="pill pill-blue" style="font-size:0.63rem;">BhashaBridge · GU</span>
              <span class="data-id">DEMO-GOV-001</span>
            </div>
            <div style="font-size:0.78rem;font-weight:600;color:var(--tx-1);">“આવકનો દાખલો માહિતી?”</div>
            <div class="tiny">Detected Gujarati · 3-step preparation checklist attached.</div>
          </div>
        </div>
      </div>
    </div>

    <div class="ln-trust">
      <div class="ln-container ln-trust-row">
        <span>FASTAPI</span>
        <span>ARGON2ID AUTH</span>
        <span>POSTGRESQL READY</span>
        <span>QT 6.12 ANDROID</span>
        <span>ZERO EXTERNAL CDNS</span>
        <span>HONEST DEMO LABELS</span>
      </div>
    </div>

    <!-- Linear-Style Feature Split: Interactive Mini Command Palette -->
    <section id="ln-features" class="ln-section">
      <div class="ln-container ln-split reveal">
        <div class="stack">
          <span class="section-eyebrow">Keyboard-First Workspace</span>
          <h2 style="font-size:clamp(1.55rem,2.8vw,2.15rem);letter-spacing:-0.03em;">Navigate twelve modules in one keystroke.</h2>
          <p class="muted" style="margin:0;">Every destination, theme switch, language toggle, and safety action is indexed inside the live <kbd>Ctrl</kbd> <kbd>K</kbd> command menu — try typing below.</p>
          <div class="row" style="gap:6px;">
            <span class="pill">Recent History</span>
            <span class="pill">Arrow Keys</span>
            <span class="pill">Focus Restore</span>
          </div>
        </div>
        <div class="ln-mini-cmd">
          <input id="lnMiniCmdFilter" type="text" placeholder="Type to filter commands (e.g. gov, kids, dark, 112)…" aria-label="Interactive command palette preview" />
          <div id="lnMiniCmdList"></div>
        </div>
      </div>
    </section>

    <!-- Stripe 3×2 Hairline Bento Grid -->
    <section id="ln-engines" class="ln-section" style="padding-top:10px;">
      <div class="ln-container">
        <div class="ln-sec-head reveal">
          <span class="section-eyebrow">Six Coordinated Engines</span>
          <h2>Modular intelligence, zero clutter.</h2>
          <p>Crisp deterministic boundaries across every citizen workflow — never invented claims.</p>
        </div>
        <div class="ln-bento-hairline reveal">
          <article class="ln-bento-cell">
            <div class="row-between"><div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><path d="M12 3l1.9 5.8a2 2 0 0 0 1.3 1.3L21 12l-5.8 1.9a2 2 0 0 0-1.3 1.3L12 21l-1.9-5.8a2 2 0 0 0-1.3-1.3L3 12l5.8-1.9a2 2 0 0 0 1.3-1.3Z"/></svg></div><span class="ln-bento-idx">01</span></div>
            <h3>BhashaBridge</h3>
            <p>English, हिन्दी, and ગુજરાતી script detection, editable transcripts, consent-gated history, and honest provider fallback.</p>
          </article>
          <article class="ln-bento-cell">
            <div class="row-between"><div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><line x1="3" y1="21" x2="21" y2="21"/><path d="M5 21V9l7-5 7 5v12"/></svg></div><span class="ln-bento-idx">02</span></div>
            <h3>Need2Path</h3>
            <p>3-step guided journeys with pause/resume timelines, inline validation, and per-profile duplicate-submit protection.</p>
          </article>
          <article class="ln-bento-cell">
            <div class="row-between"><div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z"/><polyline points="9 12 11 14 15 10"/></svg></div><span class="ln-bento-idx">03</span></div>
            <h3>EvidenceLock</h3>
            <p>Approved source registry with copyable IDs, version dates, freshness tags, and issue reporting.</p>
          </article>
          <article class="ln-bento-cell">
            <div class="row-between"><div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8Z"/><polyline points="14 2 14 8 20 8"/></svg></div><span class="ln-bento-idx">04</span></div>
            <h3>DocSense</h3>
            <p>Document metadata checklists, expiry tracking, split-pane inspector details, and readiness percentage.</p>
          </article>
          <article class="ln-bento-cell">
            <div class="row-between"><div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><circle cx="12" cy="5" r="2"/><path d="M5 9h14M12 9v5l-3 7M12 14l3 7"/></svg></div><span class="ln-bento-idx">05</span></div>
            <h3>AccessCore</h3>
            <p>Font scaling, high contrast, reduced motion/transparency, simple language, and multilingual AAC phrase tiles.</p>
          </article>
          <article class="ln-bento-cell">
            <div class="row-between"><div class="ln-bento-icon"><svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85"><path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg></div><span class="ln-bento-idx">06</span></div>
            <h3>CivicPulse</h3>
            <p>Transactional reminders, quiet hours, repeat schedules, category filters, and honest in-app notifications.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- Interactive 3-Step Story Walkthrough -->
    <section id="ln-story" class="ln-section" style="padding-top:10px;">
      <div class="ln-container">
        <div class="ln-sec-head reveal">
          <span class="section-eyebrow">Need2Path Workflow</span>
          <h2>From question to calm action in three steps.</h2>
        </div>
        <div class="ln-story reveal">
          <div class="ln-story-steps">
            <button type="button" class="ln-story-step active" data-story="0"><strong>1. Ask in your language</strong><span>Type or speak in EN, हिन्दी, or ગુજરાતી. Review your editable transcript before sending.</span></button>
            <button type="button" class="ln-story-step" data-story="1"><strong>2. Grounded plan & evidence</strong><span>Need2Path structures steps while EvidenceLock attaches clearly labelled source cards.</span></button>
            <button type="button" class="ln-story-step" data-story="2"><strong>3. Track, confirm & stay accessible</strong><span>Save documents, inspect details, complete reminders, or dial 112 with explicit confirmation.</span></button>
          </div>
          <div id="lnStoryPanel" class="ln-story-panel">
            <span class="pill" style="align-self:flex-start;background:rgba(255,207,67,0.2);color:#FFE38A;border-color:rgba(255,207,67,0.4);">Step 01 · BhashaBridge</span>
            <h3>Speak naturally. Always stay in control.</h3>
            <p>Automatic script detection switches between English, Hindi, and Gujarati instantly — with honest provider status and a consent toggle for saving history.</p>
            <button type="button" class="btn btn-yellow" style="align-self:flex-start;" id="lnStoryCta">Open Live Workspace →</button>
          </div>
        </div>
      </div>
    </section>

    <!-- Live 3-World Theme Switcher -->
    <section id="ln-worlds" class="ln-section" style="padding-top:10px;">
      <div class="ln-container" style="text-align:center;">
        <div class="ln-sec-head reveal" style="margin:0 auto 22px;">
          <span class="section-eyebrow">Live Theme Morph</span>
          <h2>One platform. Three distinct visual worlds.</h2>
          <p>Switch instantly — every world preserves the same backend, privacy isolation, and six engines.</p>
        </div>
        <div class="ln-world-pills">
          <button type="button" class="ln-world-pill active" data-ln-theme="everyday_life">Everyday Life</button>
          <button type="button" class="ln-world-pill" data-ln-theme="kids_play">Kids Play & Discover</button>
          <button type="button" class="ln-world-pill" data-ln-theme="wonderland">Wonderland</button>
        </div>
        <div style="margin-top:12px;">
          <button type="button" class="btn btn-sm" id="lnDarkToggle">Toggle Light / Dark Surface</button>
        </div>
      </div>
    </section>

    <!-- FAQ Accordion -->
    <section class="ln-section" style="padding-top:10px;">
      <div class="ln-container">
        <div class="ln-sec-head reveal" style="text-align:center;margin:0 auto 22px;">
          <span class="section-eyebrow">Trust & Clarity</span>
          <h2>Frequently asked questions.</h2>
        </div>
        <div class="ln-faq-list reveal">
          <details class="ln-faq-item">
            <summary>Does CivicSense Access submit official government applications?</summary>
            <p>No. Government pathways are clearly labelled demonstration preparation checklists (<code>DEMO-GOV-001</code>) that help citizens organize documents before visiting an authorised office or official portal.</p>
          </details>
          <details class="ln-faq-item">
            <summary>How is my personal data protected and separated?</summary>
            <p>Accounts use Argon2id password hashing, short-lived signed access tokens, and rotated hashed refresh sessions. Profile ownership is verified strictly server-side.</p>
          </details>
          <details class="ln-faq-item">
            <summary>Are the web app and Android APK using the same architecture?</summary>
            <p>Yes. The Android APK is a genuine native C++20 / Qt 6.12 / QML application (not a WebView) built to connect over HTTPS to the same FastAPI backend, six engines, and three experience themes.</p>
          </details>
          <details class="ln-faq-item">
            <summary>Can I disable the page-burning transition and animations?</summary>
            <p>Yes. Open Accessibility and set <strong>Cinematic Motion</strong> to <em>Full</em>, <em>Balanced</em>, <em>Reduced</em>, or <em>Off</em>. OS reduced-motion preferences are respected automatically, and Emergency (112) always opens instantly.</p>
          </details>
        </div>
      </div>
    </section>

    <section class="ln-container">
      <div class="ln-cta-band reveal">
        <h2>Ready to explore CivicSense Access?</h2>
        <p>Launch the interactive demo immediately, sign in to your private workspace, or download the native Qt 6.12 Android APK.</p>
        <div class="ln-cta-row">
          <button id="lnCtaGuest" class="btn btn-primary magnetic" type="button">Explore Live Demo →</button>
          <button id="lnCtaAuth" class="btn" type="button" style="background:rgba(255,255,255,0.12);color:#FFF;border-color:rgba(255,255,255,0.28);">Sign in</button>
        </div>
      </div>
    </section>

    <!-- Stripe 4-Column Footer -->
    <footer class="ln-footer">
      <div class="ln-footer-grid">
        <div class="ln-footer-col">
          <div class="brand-lockup" style="margin-bottom:10px;">
            <div class="brand-mark" style="width:24px;height:24px;border-radius:6px;" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"/></svg>
            </div>
            <strong style="color:var(--tx-1);font-size:0.9rem;">CivicSense Access</strong>
          </div>
          <p style="margin:0;max-width:30ch;line-height:1.55;">Technology should adapt to people — not make people adapt to technology.</p>
        </div>
        <div class="ln-footer-col">
          <h4>Product</h4>
          <a href="#ln-features">Command Palette</a>
          <a href="#ln-story">3-Step Workflow</a>
          <a href="#ln-worlds">Three Worlds</a>
        </div>
        <div class="ln-footer-col">
          <h4>Engines</h4>
          <a href="#ln-engines">BhashaBridge</a>
          <a href="#ln-engines">Need2Path</a>
          <a href="#ln-engines">EvidenceLock & DocSense</a>
        </div>
        <div class="ln-footer-col">
          <h4>Developers</h4>
          <a href="/docs">Live API Explorer</a>
          <a href="/healthz">Health Check</a>
          <a href="https://github.com/JS-code7/CivicSenseAccess" target="_blank" rel="noopener">GitHub Repository</a>
          <a href="https://drive.google.com/uc?export=download&amp;id=10t_RwAx_fxMUqFa6BU93BDVSIZqZbln_" target="_blank" rel="noopener">Android APK</a>
        </div>
      </div>
      <div class="ln-footer-base">
        <span>CivicSense Access · Inclusive Citizen Assistance</span>
        <span class="data-id">FastAPI · Qt 6.12 · WCAG 2.2 AA target</span>
      </div>
    </footer>
  </section>

  <!-- 2. SPLIT AUTHENTICATION -->
  <section id="authView" class="auth-view" aria-label="Account sign in">
    <div class="auth-shell">
      <div class="auth-showcase">
        <div class="splash-aurora" aria-hidden="true"></div>
        <div style="position:relative;z-index:2;" class="brand-lockup">
          <div class="brand-mark" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.8"><polyline points="20 6 9 17 4 12"/></svg>
          </div>
          <span style="font-size:1.1rem;font-weight:700;color:#FFF;">CivicSense <span style="color:#A5B4FC;">Access</span></span>
        </div>
        <img style="position:relative;z-index:2;border-radius:12px;border:1px solid rgba(255,255,255,0.16);max-height:220px;width:100%;object-fit:cover;" src="/static/civic-community-illustration.webp" alt="Inclusive community illustration" />
        <div style="position:relative;z-index:2;" class="auth-showcase-copy">
          <h2>One calm space for services, health, documents, and voice.</h2>
          <p>Argon2id password hashing, rotated refresh sessions, and strict server-side profile isolation.</p>
          <div class="row" style="margin-top:12px;gap:6px;">
            <span class="pill" style="background:rgba(255,255,255,0.10);color:#FFF;border-color:rgba(255,255,255,0.18);">BhashaBridge</span>
            <span class="pill" style="background:rgba(255,255,255,0.10);color:#FFF;border-color:rgba(255,255,255,0.18);">Need2Path</span>
            <span class="pill" style="background:rgba(255,255,255,0.10);color:#FFF;border-color:rgba(255,255,255,0.18);">EvidenceLock</span>
          </div>
        </div>
      </div>

      <div class="auth-form-pane">
        <div>
          <span class="section-eyebrow">Citizen Workspace</span>
          <h2 id="authHeading" style="font-size:1.6rem;margin-top:4px;">Welcome back</h2>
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
            <label style="font-size:0.81rem;display:flex;align-items:center;gap:7px;cursor:pointer;color:var(--tx-2);">
              <input type="checkbox" id="authRemember" /> Remember this device
            </label>
            <button id="togglePw" class="btn btn-ghost btn-sm" type="button">Show password</button>
          </div>
          <button id="authSubmit" class="btn btn-primary btn-block" type="submit">Sign in securely →</button>
        </form>
        <button id="guestBtn" class="btn btn-block" type="button">Explore as guest (Demo scope)</button>
        <div class="row-between">
          <button id="forgotBtn" class="btn btn-ghost btn-sm" type="button">Forgot password?</button>
          <button id="modeToggleBtn" class="btn btn-ghost btn-sm" type="button">Create account</button>
        </div>
        <div class="row-between" style="padding-top:10px;border-top:1px solid var(--bd-1);">
          <a href="/docs" class="tiny" style="font-weight:600;text-decoration:none;">Live API Explorer (/docs)</a>
          <span id="authEnvChip" class="pill">Checking DB…</span>
        </div>
      </div>
    </div>
  </section>

  <!-- 3. LINEAR APP SHELL -->
  <div id="mainApp" class="app-shell">
    <aside class="sidebar" aria-label="Primary navigation">
      <div class="sidebar-head">
        <div class="brand-lockup" style="min-width:0;">
          <div class="brand-mark" style="width:26px;height:26px;border-radius:7px;" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.8"><polyline points="20 6 9 17 4 12"/></svg>
          </div>
          <div class="brand-text">
            <div style="font-size:0.90rem;font-weight:700;line-height:1.1;color:var(--sidebar-brand);">CivicSense</div>
            <div style="font-size:0.60rem;color:var(--sidebar-indicator);font-weight:700;letter-spacing:0.10em;">ACCESS</div>
          </div>
        </div>
        <button id="sidebarCollapseBtn" class="sidebar-collapse-btn" type="button" aria-label="Toggle sidebar width" title="Collapse sidebar">
          <svg class="icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="15 18 9 12 15 6"/></svg>
        </button>
      </div>

      <button id="railCmdBtn" class="rail-search" type="button" aria-label="Search or jump to any screen">
        <span class="row" style="gap:6px;"><svg class="icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg><span class="rail-search-lbl">Search…</span></span>
        <kbd>⌘K</kbd>
      </button>

      <nav id="desktopNav" class="stack-sm" style="gap:1px;"></nav>

      <div style="margin-top:auto;padding-top:10px;border-top:1px solid var(--sidebar-border);" class="stack-sm">
        <button class="btn btn-danger btn-sm btn-block" type="button" data-action="emergency">
          <span class="nav-label">Emergency (112)</span>
        </button>
        <div id="sidebarMeta" class="sidebar-foot-text" style="font-size:0.69rem;color:var(--sidebar-muted);padding:0 4px;line-height:1.4;white-space:pre-line;"></div>
      </div>
    </aside>

    <!-- Mobile Bar -->
    <div class="mobile-bar">
      <button id="menuOpenBtn" class="btn btn-sm" type="button" aria-label="Open menu" style="background:var(--sidebar-surface);color:var(--sidebar-brand);border-color:var(--sidebar-border);padding:0 9px;">
        <svg class="icon-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
      </button>
      <strong style="font-size:0.92rem;color:var(--sidebar-brand);">CivicSense <span style="color:var(--sidebar-indicator);">Access</span></strong>
      <button class="btn btn-danger btn-sm" type="button" data-action="emergency" aria-label="Emergency 112" style="padding:0 9px;">112</button>
    </div>

    <div id="mobileDrawer" class="mobile-drawer" role="dialog" aria-modal="true" aria-label="Navigation menu">
      <div class="mobile-drawer-panel">
        <div class="row-between" style="padding-bottom:8px;border-bottom:1px solid var(--sidebar-border);">
          <strong style="color:var(--sidebar-brand);">CivicSense Access</strong>
          <button id="menuCloseBtn" class="btn btn-sm" type="button" aria-label="Close menu" style="background:var(--sidebar-surface);color:var(--sidebar-brand);border-color:var(--sidebar-border);">✕</button>
        </div>
        <nav id="mobileDrawerNav" class="stack-sm" style="gap:1px;"></nav>
      </div>
    </div>

    <!-- Workspace -->
    <div class="workspace">
      <header class="topbar">
        <div class="topbar-left">
          <div class="topbar-crumb"><span>CivicSense</span><span>/</span><span id="topbarCrumb">Workspace</span><span>/</span></div>
          <h1 id="topbarTitle" class="topbar-title">Home Dashboard</h1>
        </div>
        <div class="row" style="gap:6px;">
          <button id="cmdOpenBtn" class="cmd-trigger" type="button" aria-label="Open command palette">
            <svg class="icon-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
            <span class="cmd-lbl">Jump</span>
            <kbd>Ctrl K</kbd>
          </button>
          <button id="quickDarkBtn" class="btn btn-sm btn-ghost" type="button" aria-label="Toggle light or dark mode" title="Toggle Light / Dark">◐</button>
          <label for="quickLang" class="sr-only">Language</label>
          <select id="quickLang" class="input" style="width:auto;min-height:30px;padding:2px 8px;font-size:0.76rem;">
            <option value="en">EN</option>
            <option value="hi">हिन्दी</option>
            <option value="gu">ગુજરાતી</option>
          </select>
          <label for="quickTheme" class="sr-only">Experience Theme</label>
          <select id="quickTheme" class="input" style="width:auto;min-height:30px;padding:2px 8px;font-size:0.76rem;">
            <option value="everyday_life">Everyday</option>
            <option value="kids_play">Kids Play</option>
            <option value="wonderland">Wonderland</option>
          </select>
          <button id="signOutBtn" class="btn btn-sm" type="button">Sign out</button>
        </div>
      </header>

      <main id="mainContent" class="main-content" tabindex="-1"></main>
    </div>

    <nav id="mobileBottomNav" class="mobile-bottom-nav" aria-label="Quick navigation"></nav>
  </div>

  <!-- Linear Right-Side 380px Split-Pane Detail Inspector Drawer -->
  <div id="inspectorBackdrop" class="inspector-backdrop" role="dialog" aria-modal="true" aria-labelledby="inspectorTitle">
    <aside class="inspector-panel">
      <div class="inspector-head">
        <div>
          <div id="inspectorEyebrow" class="section-eyebrow">Detail Inspector</div>
          <h2 id="inspectorTitle" style="font-size:0.96rem;font-weight:700;">Details</h2>
        </div>
        <button id="inspectorCloseBtn" class="btn btn-sm btn-ghost" type="button" aria-label="Close inspector">✕</button>
      </div>
      <div id="inspectorBody" class="inspector-body"></div>
    </aside>
  </div>

  <!-- Modal -->
  <div id="modalBackdrop" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
    <div class="modal-card">
      <div class="row-between" style="margin-bottom:14px;">
        <h2 id="modalTitle" class="section-title">Dialog</h2>
        <button id="modalCloseBtn" class="btn btn-sm btn-ghost" type="button" aria-label="Close dialog">✕</button>
      </div>
      <div id="modalBody"></div>
    </div>
  </div>

  <div id="toast" class="toast" role="status" aria-live="polite"></div>

  <!-- Floating Quick-Action Pill (Ask AI / Jump / Top) -->
  <div id="csFab" class="cs-fab-pill" role="toolbar" aria-label="Quick actions" style="display:none;">
    <button type="button" id="fabAskBtn" class="fab-primary" title="Ask BhashaBridge AI">Ask AI</button>
    <button type="button" id="fabCmdBtn" title="Command Menu (Ctrl+K)">⌘K</button>
    <button type="button" id="fabTopBtn" title="Scroll to top" aria-label="Scroll to top">↑</button>
  </div>

  <script src="/static/js/icons.js"></script>
  <script src="/static/js/fire-engine.js"></script>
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
  body { margin: 0; font-family: var(--font-sans); background: var(--bg-0); color: var(--tx-1); padding: 28px 16px; }
  .wrap { max-width: 960px; margin: 0 auto; }
  .top { background: var(--surface-1); border: 1px solid var(--bd-1); border-radius: var(--radius-lg); padding: 18px 22px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; box-shadow: var(--shadow-xs); }
  .route { background: var(--surface-1); border: 1px solid var(--bd-1); border-radius: var(--radius-md); padding: 13px 16px; margin-bottom: 8px; }
  .method { display: inline-block; min-width: 62px; text-align: center; font-weight: 700; font-size: 11px; padding: 3px 8px; border-radius: 999px; color: #FFFFFF; margin-right: 10px; font-family: var(--font-mono); }
  .GET { background: #89967C; } .POST { background: #6B432E; } .PUT { background: #D49B54; color: #27231F; } .PATCH { background: #B86847; } .DELETE { background: #D77C6A; }
  a.btn { text-decoration: none; background: #27231F; color: #FFFCF7; padding: 8px 14px; border-radius: 10px; font-weight: 600; font-size: 13px; }
  button.try { float: right; border: 1px solid var(--bd-2); background: var(--surface-2); border-radius: 7px; padding: 4px 10px; cursor: pointer; font-weight: 600; font-size: 12px; color: var(--tx-1); }
  pre { background: #08090A; color: #E2E8F0; padding: 12px; border-radius: 10px; overflow-x: auto; font-size: 12px; margin: 10px 0 0; }
</style>
</head>
<body>
  <div class="wrap">
    <div class="top">
      <div>
        <h1 style="margin:0; font-size:20px; letter-spacing:-0.02em;">CivicSense Access — API Explorer</h1>
        <div style="font-size:12px; color:var(--tx-2); margin-top:3px;">Self-hosted explorer reading live <code>/openapi.json</code></div>
      </div>
      <a class="btn" href="/">← Open App</a>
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
      blocks.push(`<div class="route">${M==="GET"&&!path.includes("{")?`<button class="try" data-path="${safePath}" data-out="${id}">Try GET</button>`:""}<span class="method ${M}">${M}</span><strong style="font-family:var(--font-mono);font-size:12.5px;">${safePath}</strong><div style="font-size:12px;color:var(--tx-2);margin-top:4px;">${info.summary||""}</div><pre id="${id}" style="display:none;"></pre></div>`);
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
