"""Self-contained zero-CDN v3.0 live preview (/) and API Explorer (/docs)."""

LIVE_APP_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>CivicSense Access v3.0 — Three Adaptive Experience Themes</title>
<style>
  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans", "Noto Sans Devanagari", "Noto Sans Gujarati", sans-serif;
    background: #EBF1F6;
    color: #0F172A;
    line-height: 1.45;
  }
  .shell {
    max-width: 1180px;
    margin: 0 auto;
    padding: 18px 14px 40px;
    display: grid;
    grid-template-columns: 1fr;
    gap: 18px;
    align-items: start;
  }
  @media (min-width: 960px) {
    .shell { grid-template-columns: 430px 1fr; }
  }
  .panel {
    background: #FFFFFF;
    border: 1px solid rgba(22,52,91,0.14);
    border-radius: 20px;
    padding: 18px;
    box-shadow: 0 8px 28px rgba(22,52,91,0.06);
  }
  .theme-card {
    border-radius: 16px;
    padding: 12px;
    border: 2px solid rgba(22,52,91,0.12);
    cursor: pointer;
    transition: transform 0.14s ease, border-color 0.16s ease, box-shadow 0.16s ease;
    background: #FFFFFF;
    text-align: left;
    width: 100%;
  }
  .theme-card:hover { transform: translateY(-1px); }
  .theme-card.selected { box-shadow: 0 6px 18px rgba(0,0,0,0.09); }
  .swatches { display: flex; gap: 5px; margin-top: 6px; }
  .swatch { width: 18px; height: 18px; border-radius: 6px; border: 1px solid rgba(0,0,0,0.1); }
  .row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
  .grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
  .grid2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
  .btn {
    min-height: 44px;
    padding: 8px 12px;
    border-radius: 12px;
    border: 1px solid rgba(22,52,91,0.18);
    background: #FFFFFF;
    color: #0F172A;
    font: inherit;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
  }
  .btn.active { border-color: #078A83; background: rgba(7,138,131,0.14); color: #0F172A; }
  .section-lbl { font-size: 12px; font-weight: 700; color: #475569; margin: 12px 0 6px; }
  .phone-wrap { display: flex; justify-content: center; }
  .phone {
    width: 100%;
    max-width: 410px;
    min-height: 760px;
    border-radius: 34px;
    border: 7px solid #1E293B;
    overflow: hidden;
    display: flex;
    flex-direction: column;
    box-shadow: 0 22px 54px rgba(15,23,42,0.2);
    transition: background 0.25s ease, color 0.2s ease;
  }
  .phone.reduced-motion, .phone.reduced-motion * { transition: none !important; animation: none !important; }
  .p-head, .p-nav { padding: 12px 14px; display: flex; align-items: center; justify-content: space-between; gap: 8px; }
  .p-body { flex: 1; padding: 14px; display: flex; flex-direction: column; gap: 12px; overflow-y: auto; }
  .p-nav { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; padding: 8px; }
  .p-nav button {
    min-height: 48px;
    border: 1px solid transparent;
    background: transparent;
    color: inherit;
    border-radius: 12px;
    font: inherit;
    font-size: 11px;
    font-weight: 700;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 2px;
  }
  .p-card { padding: 14px; border: 1px solid transparent; transition: background 0.2s ease; }
  .p-btn {
    min-height: 48px;
    padding: 8px 12px;
    font: inherit;
    font-weight: 700;
    font-size: 13px;
    cursor: pointer;
    border: 1px solid transparent;
  }
  .pill {
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 999px;
  }
  .glass-on { backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); }
  .modal-bg {
    position: fixed; inset: 0; background: rgba(15,23,42,0.55);
    display: none; align-items: center; justify-content: center; padding: 16px; z-index: 99;
  }
  .modal-bg.open { display: flex; }
  .modal { background: #FFFFFF; color: #0F172A; border-radius: 20px; padding: 20px; max-width: 360px; width: 100%; }
</style>
</head>
<body>
<div class="shell">

  <!-- Left: Choose Your CivicSense Experience -->
  <div class="panel">
    <div class="row" style="justify-content:space-between;">
      <span class="pill" style="background:rgba(7,138,131,0.14);color:#078A83;">v3.0 Adaptive Experience</span>
      <span style="font-size:12px;color:#64748B;">Zero-CDN • Interactive</span>
    </div>
    <h1 style="margin:10px 0 4px;font-size:21px;">Choose Your CivicSense Experience</h1>
    <p style="margin:0 0 12px;font-size:13px;color:#475569;">
      Three genuine design systems inside <strong>one</strong> CivicSense app. Switching themes never resets your tasks, documents, or reminders.
    </p>

    <div style="display:flex;flex-direction:column;gap:10px;" id="themeCards"></div>

    <div class="section-lbl">Language (BhashaBridge)</div>
    <div class="grid3">
      <button class="btn" data-lang="en">English</button>
      <button class="btn" data-lang="hi">हिन्दी</button>
      <button class="btn" data-lang="gu">ગુજરાતી</button>
    </div>

    <div class="section-lbl">Surface Mode (AccessCore)</div>
    <div class="grid3">
      <button class="btn" data-surf="glass">Glass</button>
      <button class="btn" data-surf="solid">Solid</button>
      <button class="btn" data-surf="contrast">High Contrast</button>
    </div>

    <div class="section-lbl">Display Options</div>
    <div class="grid2">
      <button class="btn" id="toggleDark">Theme: Light</button>
      <button class="btn" id="toggleMotion">Motion: On</button>
    </div>

    <div class="section-lbl">Large Text Scale: <span id="scaleVal">100%</span></div>
    <input id="scaleSlider" type="range" min="95" max="135" value="100" style="width:100%;" />

    <div class="row" style="margin-top:12px;">
      <button class="btn" id="restoreBtn" style="flex:1;">Restore Default</button>
    </div>
  </div>

  <!-- Right: Interactive Phone Preview -->
  <div class="phone-wrap">
    <div id="phone" class="phone">
      <header id="pHead" class="p-head"></header>
      <main id="pBody" class="p-body"></main>
      <nav id="pNav" class="p-nav"></nav>
    </div>
  </div>
</div>

<!-- Confirmation Modal -->
<div id="modalBg" class="modal-bg">
  <div class="modal">
    <h3 id="modalTitle" style="margin:0 0 8px;">Confirm</h3>
    <p id="modalMsg" style="margin:0 0 16px;font-size:14px;color:#475569;"></p>
    <div class="grid2">
      <button class="btn" id="modalCancel">Cancel</button>
      <button class="btn" id="modalOk" style="background:#16345B;color:#FFFFFF;border:none;">Confirm</button>
    </div>
  </div>
</div>

<script>
const THEMES = {
  kids_play: {
    id: "kids_play",
    name: "Kids Play & Discover",
    shortDesc: "Playful, colourful, educational & guardian-safe",
    swatches: ["#0284C7", "#14B8A6", "#FBBF24", "#F97316", "#A855F7"],
    radius: 22,
    minTouch: 52,
    defaultScale: 106,
    labels: {
      home: "Discover", health: "Healthy Me", gov: "Helpers", daily: "My Day", myspace: "Badges",
      askTitle: "Ask Buddy Guide!", navHint: "Learning Path • Guardian-Safe"
    },
    light: {
      bg: "linear-gradient(155deg, #E0F2FE 0%, #FDF4E3 52%, #DCFCE7 100%)",
      card: "#FFFFFF", glass: "rgba(255,255,255,0.86)", text: "#0F2942", muted: "#355575",
      primary: "#0284C7", accent: "#14B8A6", accent2: "#F97316", badgeBg: "rgba(251,191,36,0.28)",
      badgeFg: "#92400E", border: "rgba(2,132,199,0.24)"
    },
    dark: {
      bg: "linear-gradient(155deg, #0F1D36 0%, #162A4D 55%, #1E293B 100%)",
      card: "#1B335C", glass: "rgba(27,51,92,0.86)", text: "#F8FAFC", muted: "#BAE6FD",
      primary: "#38BDF8", accent: "#FBBF24", accent2: "#FB7185", badgeBg: "rgba(251,191,36,0.22)",
      badgeFg: "#FDE68A", border: "rgba(125,211,252,0.36)"
    }
  },
  everyday_life: {
    id: "everyday_life",
    name: "Everyday Life",
    shortDesc: "Clean, modern, practical & efficient daily companion",
    swatches: ["#16345B", "#1E5B93", "#078A83", "#10B981", "#D97706"],
    radius: 16,
    minTouch: 48,
    defaultScale: 100,
    labels: {
      home: "Home", health: "Health", gov: "Gov", daily: "Daily", myspace: "My Space",
      askTitle: "Ask CivicSense", navHint: "Aurora Glass • 6 Engines"
    },
    light: {
      bg: "linear-gradient(155deg, #F1F5F9 0%, #E6F4F3 52%, #EEF2FF 100%)",
      card: "#FFFFFF", glass: "rgba(255,255,255,0.84)", text: "#0F172A", muted: "#475569",
      primary: "#16345B", accent: "#078A83", accent2: "#1E5B93", badgeBg: "rgba(7,138,131,0.14)",
      badgeFg: "#078A83", border: "rgba(22,52,91,0.15)"
    },
    dark: {
      bg: "linear-gradient(155deg, #0B1628 0%, #0F2038 55%, #0F172A 100%)",
      card: "#13233D", glass: "rgba(19,35,61,0.84)", text: "#F8FAFC", muted: "#CBD5E1",
      primary: "#38BDF8", accent: "#2DD4BF", accent2: "#60A5FA", badgeBg: "rgba(45,212,191,0.18)",
      badgeFg: "#5EEAD4", border: "rgba(148,163,184,0.26)"
    }
  },
  wonderland: {
    id: "wonderland",
    name: "Wonderland Experience",
    shortDesc: "Peaceful, dignified, storybook-inspired & easy to read",
    swatches: ["#FBF8F1", "#2E6F65", "#7E6BA6", "#C88A5B", "#1A314A"],
    radius: 20,
    minTouch: 56,
    defaultScale: 112,
    labels: {
      home: "Garden Path", health: "Health Space", gov: "Services", daily: "My Journey", myspace: "My Space",
      askTitle: "Helpful Guide (Ask)", navHint: "Calm Storybook View • Dignified & Clear"
    },
    light: {
      bg: "linear-gradient(160deg, #FBF8F1 0%, #EEF4F1 55%, #F3EFF8 100%)",
      card: "#FFFEF9", glass: "rgba(255,254,249,0.90)", text: "#1A314A", muted: "#3E5871",
      primary: "#2E6F65", accent: "#7E6BA6", accent2: "#C88A5B", badgeBg: "rgba(126,107,166,0.16)",
      badgeFg: "#4C3C78", border: "rgba(26,49,74,0.16)"
    },
    dark: {
      bg: "linear-gradient(160deg, #18222C 0%, #1E2D36 55%, #242130 100%)",
      card: "#22313F", glass: "rgba(34,49,63,0.88)", text: "#F9F6EE", muted: "#E0DBCC",
      primary: "#7DB3A4", accent: "#D8B4F8", accent2: "#F4C29F", badgeBg: "rgba(216,180,248,0.20)",
      badgeFg: "#E9D5FF", border: "rgba(230,226,214,0.28)"
    }
  }
};

const ENGINES = [
  { id: "Bhasha", full: "BhashaBridge", desc: "Voice/text input, EN/HI/GU script detection, editable transcript." },
  { id: "Need2Path", full: "Need2Path", desc: "Deterministic state machine & minimum missing-field questions." },
  { id: "Evidence", full: "EvidenceLock", desc: "Approved source registry & citations. Refuses unverified claims." },
  { id: "DocSense", full: "DocSense", desc: "Checklist & expiry readiness. OCR suggestions never authenticate." },
  { id: "Access", full: "AccessCore", desc: "Themes, High Contrast, Large Text, Reduced Motion, AAC." },
  { id: "Pulse", full: "CivicPulse", desc: "Optional notifications, quiet hours & delivery state tracking." }
];

const GREETINGS = {
  en: { kids_play: "Ready to explore & learn today?", everyday_life: "How can CivicSense help today?", wonderland: "Welcome. What would you like help with today?" },
  hi: { kids_play: "आज कुछ नया सीखने के लिए तैयार हैं?", everyday_life: "CivicSense आज आपकी कैसे मदद कर सकता है?", wonderland: "स्वागत है। आज हम किस काम में सहायता करें?" },
  gu: { kids_play: "આજે કંઈક નવું શીખવા તૈયાર છો?", everyday_life: "CivicSense આજે તમારી કેવી રીતે મદદ કરી શકે?", wonderland: "સ્વાગત છે. આજે તમને શેમાં મદદ જોઈએ છે?" }
};

const state = {
  theme: "everyday_life",
  dark: false,
  surf: "glass",
  lang: "en",
  scale: 100,
  reducedMotion: false,
  tab: "home",
  selectedEngine: 0,
  badges: [
    { name: "Organized Docs", done: true },
    { name: "Safe Question", done: true },
    { name: "Daily Check-in", done: false }
  ],
  meds: [{ name: "Evening Vitamin (User-entered)", time: "20:00", taken: false }],
  bills: [{ name: "Electricity Bill (DEMO)", due: "2026-12-30", paid: false }]
};

const $ = id => document.getElementById(id);

function showModal(title, msg, onOk) {
  $("modalTitle").textContent = title;
  $("modalMsg").textContent = msg;
  $("modalBg").classList.add("open");
  $("modalCancel").onclick = () => $("modalBg").classList.remove("open");
  $("modalOk").onclick = () => { $("modalBg").classList.remove("open"); onOk(); };
}

function getPalette() {
  const t = THEMES[state.theme];
  if (state.surf === "contrast") {
    return state.dark
      ? { bg: "#000000", card: "#000000", glass: "#000000", text: "#FFFFFF", muted: "#FFFFFF", primary: "#00E5FF", accent: "#FFD600", accent2: "#69F0AE", badgeBg: "#000000", badgeFg: "#FFD600", border: "#FFFFFF" }
      : { bg: "#FFFFFF", card: "#FFFFFF", glass: "#FFFFFF", text: "#000000", muted: "#000000", primary: "#003366", accent: "#00665C", accent2: "#5B21B6", badgeBg: "#FFFFFF", badgeFg: "#003366", border: "#000000" };
  }
  return state.dark ? t.dark : t.light;
}

function heroIllustration(themeId, p) {
  if (themeId === "kids_play") {
    return `<svg viewBox="0 0 280 78" width="100%" height="78" aria-label="Friendly Kids Companion Illustration">
      <rect x="0" y="0" width="280" height="78" rx="16" fill="${p.primary}" fill-opacity="0.12"/>
      <circle cx="48" cy="40" r="22" fill="${p.primary}"/>
      <circle cx="41" cy="36" r="3" fill="#FFF"/><circle cx="55" cy="36" r="3" fill="#FFF"/>
      <path d="M40 46 Q48 53 56 46" stroke="#FFF" stroke-width="3" fill="none" stroke-linecap="round"/>
      <circle cx="118" cy="24" r="7" fill="${p.accent}"/><circle cx="195" cy="54" r="6" fill="${p.accent2}"/>
      <path d="M80 44 Q130 16 175 44 T255 36" stroke="${p.accent}" stroke-width="4" stroke-dasharray="6 6" fill="none"/>
      <polygon points="248,18 252,27 262,28 254,34 256,44 248,38 240,44 242,34 234,28 244,27" fill="#FBBF24"/>
    </svg>`;
  }
  if (themeId === "wonderland") {
    return `<svg viewBox="0 0 280 78" width="100%" height="78" aria-label="Calm Garden Path Illustration">
      <rect x="0" y="0" width="280" height="78" rx="16" fill="${p.primary}" fill-opacity="0.10"/>
      <circle cx="226" cy="26" r="14" fill="${p.accent2}" fill-opacity="0.35"/>
      <ellipse cx="72" cy="26" rx="28" ry="10" fill="${p.card}" fill-opacity="0.85"/>
      <ellipse cx="146" cy="22" rx="24" ry="8" fill="${p.card}" fill-opacity="0.72"/>
      <path d="M0 64 Q80 48 160 60 T280 54 L280 78 L0 78 Z" fill="${p.primary}" fill-opacity="0.22"/>
      <path d="M22 76 Q108 54 148 56 T245 76" stroke="${p.accent}" stroke-width="3" fill="none" stroke-linecap="round"/>
      <circle cx="88" cy="54" r="4" fill="${p.accent}"/><circle cx="176" cy="52" r="4" fill="${p.accent2}"/>
    </svg>`;
  }
  return `<svg viewBox="0 0 280 62" width="100%" height="62" aria-label="Aurora Geometric Banner">
    <rect x="0" y="0" width="280" height="62" rx="14" fill="${p.primary}" fill-opacity="0.09"/>
    <path d="M0 44 Q90 12 180 38 T280 20" stroke="${p.accent}" stroke-width="3" fill="none"/>
    <path d="M0 54 Q110 26 200 48 T280 32" stroke="${p.primary}" stroke-width="2" stroke-opacity="0.45" fill="none"/>
    <circle cx="180" cy="38" r="5" fill="${p.accent}"/>
  </svg>`;
}

function engineDiagramSvg(p) {
  const stepW = 54, gap = 6;
  const nodes = ENGINES.map((e, i) => {
    const x = 6 + i * (stepW + gap);
    const active = i === state.selectedEngine;
    return `<g style="cursor:pointer;" onclick="selectEngine(${i})">
      <rect x="${x}" y="12" width="${stepW}" height="38" rx="10" fill="${active ? p.primary : p.card}" stroke="${active ? p.accent : p.border}" stroke-width="${active ? 2.5 : 1.5}"/>
      <text x="${x + stepW/2}" y="35" text-anchor="middle" font-size="9" font-weight="700" fill="${active ? '#FFFFFF' : p.text}">${e.id}</text>
    </g>`;
  }).join("");
  return `<svg viewBox="0 0 364 62" width="100%" height="62" aria-label="Six-Engine Interactive Workflow Diagram">${nodes}</svg>`;
}

function docReadinessChart(p) {
  return `<svg viewBox="0 0 320 90" width="100%" height="90" aria-label="Document Readiness Chart (DEMO DATA)">
    <text x="4" y="16" font-size="11" font-weight="700" fill="${p.text}">Added (1)</text>
    <rect x="92" y="6" width="210" height="14" rx="7" fill="${p.border}"/>
    <rect x="92" y="6" width="140" height="14" rx="7" fill="${p.accent}"/>
    <text x="4" y="44" font-size="11" font-weight="700" fill="${p.text}">Missing (1)</text>
    <rect x="92" y="34" width="210" height="14" rx="7" fill="${p.border}"/>
    <rect x="92" y="34" width="90" height="14" rx="7" fill="#D97706"/>
    <text x="4" y="72" font-size="11" font-weight="700" fill="${p.text}">Review (1)</text>
    <rect x="92" y="62" width="210" height="14" rx="7" fill="${p.border}"/>
    <rect x="92" y="62" width="60" height="14" rx="7" fill="${p.accent2}"/>
  </svg>`;
}

window.selectEngine = (i) => { state.selectedEngine = i; render(); };

function renderThemeCards() {
  $("themeCards").innerHTML = Object.values(THEMES).map(t => {
    const sel = state.theme === t.id;
    return `<button class="theme-card ${sel ? "selected" : ""}" style="border-color:${sel ? t.swatches[0] : "rgba(22,52,91,0.14)"};" data-theme="${t.id}">
      <div class="row" style="justify-content:space-between;">
        <strong style="font-size:14px;">${t.name}</strong>
        <span class="pill" style="background:${sel ? t.swatches[0] : "#E2E8F0"};color:${sel ? "#FFF" : "#334155"};">${sel ? "Active" : "Select"}</span>
      </div>
      <div style="font-size:12px;color:#475569;margin-top:2px;">${t.shortDesc}</div>
      <div class="swatches">${t.swatches.map(c => `<span class="swatch" style="background:${c};"></span>`).join("")}</div>
    </button>`;
  }).join("");
  document.querySelectorAll("[data-theme]").forEach(btn => {
    btn.onclick = () => {
      state.theme = btn.dataset.theme;
      state.scale = THEMES[state.theme].defaultScale;
      $("scaleSlider").value = state.scale;
      render();
    };
  });
}

function render() {
  renderThemeCards();
  const t = THEMES[state.theme];
  const p = getPalette();
  const phone = $("phone");
  const isGlass = state.surf === "glass";
  const borderW = state.surf === "contrast" ? "2px" : "1px";

  phone.style.background = p.bg;
  phone.style.color = p.text;
  phone.style.fontSize = `${state.scale}%`;
  phone.classList.toggle("reduced-motion", state.reducedMotion);

  $("scaleVal").textContent = `${state.scale}%`;
  $("toggleDark").textContent = `Theme: ${state.dark ? "Dark" : "Light"}`;
  $("toggleMotion").textContent = `Motion: ${state.reducedMotion ? "Reduced" : "On"}`;
  document.querySelectorAll("[data-lang]").forEach(b => b.classList.toggle("active", b.dataset.lang === state.lang));
  document.querySelectorAll("[data-surf]").forEach(b => b.classList.toggle("active", b.dataset.surf === state.surf));

  const head = $("pHead");
  head.className = `p-head ${isGlass ? "glass-on" : ""}`;
  head.style.background = isGlass ? p.glass : p.card;
  head.style.borderBottom = `${borderW} solid ${p.border}`;
  head.innerHTML = `<div>
    <div style="font-weight:800;font-size:15px;">CivicSense • ${t.name}</div>
    <div style="font-size:11px;color:${p.muted};font-weight:600;">${t.labels.navHint}</div>
  </div>
  <button id="sosBtn" class="p-btn" style="min-height:36px;padding:4px 10px;border-radius:10px;background:#DC2626;color:#FFF;font-size:12px;">SOS</button>`;
  $("sosBtn").onclick = () => showModal("Emergency Plan (tel:112)", "User-initiated dial only. CivicSense never claims dispatch without verified response.", () => {});

  const cardStyle = `background:${isGlass ? p.glass : p.card};border:${borderW} solid ${p.border};border-radius:${t.radius}px;`;
  const primaryBtn = `background:${p.primary};color:#FFFFFF;border-radius:${Math.max(10, t.radius-6)}px;min-height:${t.minTouch}px;width:100%;`;
  const softBtn = `background:${p.card};color:${p.text};border:${borderW} solid ${p.border};border-radius:${Math.max(10, t.radius-6)}px;min-height:${t.minTouch}px;`;

  let bodyHtml = "";
  if (state.tab === "home") {
    const selEng = ENGINES[state.selectedEngine];
    bodyHtml = `
      <div class="p-card" style="${cardStyle}">
        ${heroIllustration(state.theme, p)}
        <div style="margin-top:8px;">
          <span class="pill" style="background:${p.badgeBg};color:${p.badgeFg};">${state.lang.toUpperCase()} • ${state.surf === "contrast" ? "High Contrast" : state.theme === "kids_play" ? "Guardian-Safe Mode" : "Demo Mode"}</span>
        </div>
        <h2 style="margin:8px 0 10px;font-size:18px;line-height:1.25;">${GREETINGS[state.lang][state.theme]}</h2>
        <button class="p-btn" id="askQuick" style="${primaryBtn}">${t.labels.askTitle}</button>
      </div>

      <div class="p-card" style="${cardStyle}">
        <div style="font-weight:700;font-size:13px;margin-bottom:4px;">Interactive Six-Engine Flow (Tap a Node)</div>
        ${engineDiagramSvg(p)}
        <div style="font-size:12px;color:${p.muted};margin-top:4px;"><strong>${selEng.full}:</strong> ${selEng.desc}</div>
      </div>

      ${state.theme === "kids_play" ? `
        <div class="p-card" style="${cardStyle}">
          <div style="font-weight:700;font-size:13px;margin-bottom:6px;">Friendly Progress Badges (No Streak Pressure)</div>
          <div class="row">
            ${state.badges.map((b, i) => `<button class="p-btn" data-bi="${i}" style="${softBtn}padding:6px 10px;min-height:40px;font-size:12px;">${b.done ? "★" : "☆"} ${b.name}</button>`).join("")}
          </div>
          <div style="font-size:11px;color:${p.muted};margin-top:6px;">Guardian controls active: no public chat, no ads, no private sharing.</div>
        </div>
      ` : ""}
    `;
  } else if (state.tab === "health") {
    const m = state.meds[0];
    bodyHtml = `
      <div class="p-card" style="${cardStyle}">
        <span class="pill" style="background:rgba(217,119,6,0.16);color:#92400E;">Non-Diagnostic • Local Only</span>
        <h3 style="margin:8px 0 6px;">${t.labels.health}</h3>
        <div class="row" style="justify-content:space-between;font-size:13px;">
          <div><strong>${m.name}</strong><br/><span style="color:${p.muted};">${m.time} • ${m.taken ? "Taken (Local)" : "Pending"}</span></div>
          <button id="medToggle" class="p-btn" style="${softBtn}padding:6px 10px;min-height:42px;">${m.taken ? "Undo" : "Mark Taken"}</button>
        </div>
      </div>
      <div class="p-card" style="${cardStyle}">
        <div style="font-weight:700;font-size:13px;">Allergy Uncertainty Guard</div>
        <div style="font-size:12px;color:${p.muted};margin-top:4px;">Text matching only reports <em>Declared allergen found</em>, <em>May contain</em>, <em>No match visible</em>, or <em>Unable to verify</em>. Never guarantees food safety.</div>
      </div>
    `;
  } else if (state.tab === "gov") {
    bodyHtml = `
      <div class="p-card" style="${cardStyle}">
        <span class="pill" style="background:rgba(217,119,6,0.16);color:#92400E;">DEMO PACK • NOT OFFICIAL</span>
        <h3 style="margin:8px 0 4px;">Document Readiness (DEMO DATA)</h3>
        ${docReadinessChart(p)}
        <div style="font-size:12px;color:${p.muted};">Potential-match pathway only — never official eligibility or portal submission.</div>
      </div>
    `;
  } else if (state.tab === "everyday") {
    const b = state.bills[0];
    bodyHtml = `
      <div class="p-card" style="${cardStyle}">
        <h3 style="margin:0 0 8px;">${t.labels.daily} — Bills & Planner</h3>
        <div class="row" style="justify-content:space-between;font-size:13px;">
          <div><strong>${b.name}</strong><br/><span style="color:${p.muted};">Due ${b.due} • ${b.paid ? "Paid (Local)" : "Upcoming"}</span></div>
          <button id="billToggle" class="p-btn" style="${softBtn}padding:6px 10px;min-height:42px;">${b.paid ? "Mark Unpaid" : "Mark Paid"}</button>
        </div>
        <div style="font-size:11px;color:${p.muted};margin-top:8px;">Offline tracking only. No payment processing without authorised integration.</div>
      </div>
    `;
  } else {
    bodyHtml = `
      <div class="p-card" style="${cardStyle}">
        <h3 style="margin:0 0 6px;">${t.labels.myspace} & Safety</h3>
        <div style="font-size:12px;color:${p.muted};line-height:1.6;">
          • <strong>Active Theme:</strong> ${t.name}<br/>
          • <strong>Data Preserved:</strong> Meds, bills & badges stay intact when switching themes.<br/>
          • <strong>AAC-First:</strong> Confirm before speaking aloud.<br/>
          • <strong>EEG Research:</strong> Simulation only — no thought decoding.
        </div>
      </div>
    `;
  }

  $("pBody").innerHTML = bodyHtml;
  if ($("askQuick")) $("askQuick").onclick = () => showModal(t.labels.askTitle, "Live DemoProvider runs deterministic BhashaBridge → Need2Path → EvidenceLock guidance with source DEMO-GOV-001.", () => {});
  if ($("medToggle")) $("medToggle").onclick = () => { state.meds[0].taken = !state.meds[0].taken; render(); };
  if ($("billToggle")) $("billToggle").onclick = () => { state.bills[0].paid = !state.bills[0].paid; render(); };
  document.querySelectorAll("[data-bi]").forEach(btn => btn.onclick = () => {
    const i = Number(btn.dataset.bi);
    state.badges[i].done = !state.badges[i].done;
    render();
  });

  const nav = $("pNav");
  nav.className = `p-nav ${isGlass ? "glass-on" : ""}`;
  nav.style.background = isGlass ? p.glass : p.card;
  nav.style.borderTop = `${borderW} solid ${p.border}`;
  const tabs = [
    ["home", t.labels.home],
    ["health", t.labels.health],
    ["gov", t.labels.gov],
    ["everyday", t.labels.daily],
    ["myspace", t.labels.myspace]
  ];
  nav.innerHTML = tabs.map(([id, label]) => {
    const active = state.tab === id;
    return `<button data-tab="${id}" style="background:${active ? p.badgeBg : "transparent"};color:${active ? p.primary : p.text};border-color:${active ? p.border : "transparent"};">${label}</button>`;
  }).join("");
  nav.querySelectorAll("[data-tab]").forEach(b => b.onclick = () => { state.tab = b.dataset.tab; render(); });
}

document.querySelectorAll("[data-lang]").forEach(b => b.onclick = () => { state.lang = b.dataset.lang; render(); });
document.querySelectorAll("[data-surf]").forEach(b => b.onclick = () => { state.surf = b.dataset.surf; render(); });
$("toggleDark").onclick = () => { state.dark = !state.dark; render(); };
$("toggleMotion").onclick = () => { state.reducedMotion = !state.reducedMotion; render(); };
$("scaleSlider").oninput = e => { state.scale = Number(e.target.value); render(); };
$("restoreBtn").onclick = () => {
  state.theme = "everyday_life"; state.dark = false; state.surf = "glass"; state.scale = 100; state.reducedMotion = false;
  $("scaleSlider").value = 100;
  render();
};

render();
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
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: #F1F5F9;
    color: #0F172A;
    padding: 24px 16px;
  }
  .wrap { max-width: 960px; margin: 0 auto; }
  .top {
    background: #FFFFFF;
    border: 1px solid rgba(22,52,91,0.14);
    border-radius: 16px;
    padding: 18px 20px;
    margin-bottom: 16px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
  }
  .route {
    background: #FFFFFF;
    border: 1px solid rgba(22,52,91,0.14);
    border-radius: 14px;
    padding: 12px 16px;
    margin-bottom: 10px;
  }
  .method {
    display: inline-block;
    min-width: 58px;
    text-align: center;
    font-weight: 800;
    font-size: 12px;
    padding: 4px 8px;
    border-radius: 8px;
    color: #FFFFFF;
    margin-right: 8px;
  }
  .GET { background: #078A83; }
  .POST { background: #1E5B93; }
  .DELETE { background: #DC2626; }
  a.btn {
    text-decoration: none;
    background: #16345B;
    color: #FFFFFF;
    padding: 10px 14px;
    border-radius: 10px;
    font-weight: 600;
    font-size: 13px;
  }
  button.try {
    float: right;
    border: 1px solid rgba(22,52,91,0.2);
    background: #F8FAFC;
    border-radius: 8px;
    padding: 4px 10px;
    cursor: pointer;
    font-weight: 600;
    font-size: 12px;
  }
  pre {
    background: #0F172A;
    color: #E2E8F0;
    padding: 12px;
    border-radius: 10px;
    overflow-x: auto;
    font-size: 12px;
    margin: 10px 0 0;
  }
</style>
</head>
<body>
  <div class="wrap">
    <div class="top">
      <div>
        <h1 style="margin:0; font-size:20px;">CivicSense Access — API Explorer</h1>
        <div style="font-size:13px; color:#475569;">Zero-CDN explorer reading live <code>/openapi.json</code></div>
      </div>
      <a class="btn" href="/">← Open Interactive App Preview</a>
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
      blocks.push(`
        <div class="route">
          ${M === "GET" && !path.includes("{") ? `<button class="try" data-path="${path}" data-out="${id}">Try GET</button>` : ""}
          <span class="method ${M}">${M}</span>
          <strong style="font-family:monospace;">${path}</strong>
          <div style="font-size:12px; color:#475569; margin-top:4px;">${info.summary || ""}</div>
          <pre id="${id}" style="display:none;"></pre>
        </div>
      `);
    }
  }
  el.innerHTML = blocks.join("");
  el.querySelectorAll(".try").forEach(btn => {
    btn.onclick = async () => {
      const out = document.getElementById(btn.dataset.out);
      out.style.display = "block";
      out.textContent = "Loading...";
      const res = await fetch(btn.dataset.path);
      out.textContent = JSON.stringify(await res.json(), null, 2);
    };
  });
}).catch(err => {
  document.getElementById("routes").textContent = "Failed to load /openapi.json: " + err.message;
});
</script>
</body>
</html>
"""
