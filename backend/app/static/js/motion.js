/* ==========================================================================
   CivicSense Access — Cinematic Motion Engine v7.0
   - Signature Page-Burning / Paper-Dissolve Transition (SVG turbulence + Canvas2D embers)
   - IntersectionObserver Scroll-Triggered Reveals & Real-Value KPI Count-Up
   - Scroll Progress Hairline & Subtle Parallax
   - Desktop Pointer Tilt, Specular Light Sweep & Subtle Magnetic Buttons
   Strictly respects Cinematic Motion setting (full | balanced | reduced | off)
   and OS prefers-reduced-motion: reduce.
   ========================================================================== */
(function (global) {
  let _mode = localStorage.getItem("cs_cinematic_motion") || "full";
  let _burnTimer = null;
  let _emberRaf = null;
  let _revealObs = null;
  let _scrollBound = false;

  const prefersReduced = () =>
    Boolean(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

  function effectiveMode() {
    if (prefersReduced()) return "reduced";
    if (document.documentElement.getAttribute("data-reduced-motion") === "true") return "reduced";
    return _mode;
  }

  function setMode(mode) {
    const valid = ["full", "balanced", "reduced", "off"];
    _mode = valid.includes(mode) ? mode : "full";
    localStorage.setItem("cs_cinematic_motion", _mode);
    document.documentElement.setAttribute("data-motion", _mode);
  }

  function getMode() { return _mode; }

  // Lightweight glowing ember particle burst sweeping diagonally with the burn edge
  function spawnEmbers(canvas, durationMs) {
    const ctx = canvas.getContext("2d");
    if (!ctx) return;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = window.innerWidth;
    const h = window.innerHeight;
    canvas.width = Math.floor(w * dpr);
    canvas.height = Math.floor(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    const count = 34;
    const particles = [];
    const start = performance.now();

    function frame(now) {
      const elapsed = now - start;
      const p = Math.min(elapsed / durationMs, 1);
      ctx.clearRect(0, 0, w, h);

      // Diagonal burn front moves from bottom-right/right toward top-left
      const frontX = w * (1.1 - p * 1.25);

      if (p < 0.85 && particles.length < count) {
        const py = Math.random() * h;
        const px = frontX + (Math.random() - 0.5) * 90 + (py / h - 0.5) * w * 0.28;
        particles.push({
          x: px, y: py,
          vx: -1.1 - Math.random() * 1.6,
          vy: -0.9 - Math.random() * 1.9,
          r: 1.4 + Math.random() * 2.8,
          life: 1,
          decay: 0.02 + Math.random() * 0.025,
          hue: Math.random() > 0.35 ? 34 : 46,
        });
      }

      for (let i = particles.length - 1; i >= 0; i--) {
        const pt = particles[i];
        pt.x += pt.vx;
        pt.y += pt.vy;
        pt.life -= pt.decay;
        if (pt.life <= 0) { particles.splice(i, 1); continue; }
        ctx.beginPath();
        const grad = ctx.createRadialGradient(pt.x, pt.y, 0, pt.x, pt.y, pt.r * 2.6);
        grad.addColorStop(0, `hsla(${pt.hue}, 100%, 76%, ${pt.life * 0.95})`);
        grad.addColorStop(0.45, `hsla(${pt.hue - 14}, 96%, 54%, ${pt.life * 0.55})`);
        grad.addColorStop(1, `hsla(${pt.hue - 20}, 90%, 35%, 0)`);
        ctx.fillStyle = grad;
        ctx.arc(pt.x, pt.y, pt.r * 2.6, 0, Math.PI * 2);
        ctx.fill();
      }

      if (p < 1 || particles.length > 0) {
        _emberRaf = requestAnimationFrame(frame);
      } else {
        ctx.clearRect(0, 0, w, h);
        _emberRaf = null;
      }
    }
    if (_emberRaf) cancelAnimationFrame(_emberRaf);
    _emberRaf = requestAnimationFrame(frame);
  }

  function runPageBurn(onSwap, options = {}) {
    const mode = options.forceInstant ? "off" : effectiveMode();
    const layer = document.getElementById("pageBurnLayer");
    const canvas = document.getElementById("pageBurnEmbers");
    const main = document.getElementById("mainContent");

    if (mode === "off" || !layer) {
      if (typeof onSwap === "function") onSwap();
      return;
    }

    if (mode === "reduced") {
      if (typeof onSwap === "function") onSwap();
      if (main) {
        main.classList.remove("page-enter", "page-enter-fade");
        void main.offsetWidth;
        main.classList.add("page-enter-fade");
      }
      return;
    }

    // Full or Balanced signature page-burning dissolve
    clearTimeout(_burnTimer);
    layer.className = `page-burn-layer mode-${mode}`;
    void layer.offsetWidth; // restart CSS keyframe cleanly
    layer.classList.add("active");

    const dur = mode === "full" ? 640 : 480;
    if (mode === "full" && canvas) {
      spawnEmbers(canvas, dur);
    } else if (canvas) {
      const ctx = canvas.getContext("2d");
      if (ctx) ctx.clearRect(0, 0, canvas.width, canvas.height);
    }

    // Swap screen content smoothly beneath the sweeping dissolve front
    setTimeout(() => {
      if (typeof onSwap === "function") onSwap();
      if (main) {
        main.classList.remove("page-enter", "page-enter-fade");
        void main.offsetWidth;
        main.classList.add("page-enter");
      }
    }, Math.round(dur * 0.28));

    _burnTimer = setTimeout(() => {
      layer.classList.remove("active");
    }, dur + 120);
  }

  function animateCount(el) {
    if (el.dataset.counted === "1") return;
    el.dataset.counted = "1";
    const target = Number(el.dataset.countTo);
    const suffix = el.dataset.suffix || "";
    if (!Number.isFinite(target) || effectiveMode() === "off" || effectiveMode() === "reduced") {
      el.textContent = String(target) + suffix;
      return;
    }
    const dur = 520;
    const t0 = performance.now();
    el.textContent = String(target) + suffix;
    function step(now) {
      const p = Math.max(0, Math.min((now - t0) / dur, 1));
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = String(Math.round(target * eased)) + suffix;
      if (p < 1) requestAnimationFrame(step);
      else el.textContent = String(target) + suffix;
    }
    requestAnimationFrame(step);
  }

  function observeReveals(root) {
    if (!root) return;
    const items = root.querySelectorAll(".reveal");
    const counters = root.querySelectorAll("[data-count-to]");
    const mode = effectiveMode();

    if (mode === "reduced" || mode === "off" || !("IntersectionObserver" in window)) {
      items.forEach((el) => el.classList.add("in-view"));
      counters.forEach(animateCount);
      return;
    }

    if (_revealObs) _revealObs.disconnect();
    _revealObs = new IntersectionObserver(
      (entries) => {
        for (const en of entries) {
          if (en.isIntersecting) {
            en.target.classList.add("in-view");
            en.target.querySelectorAll("[data-count-to]").forEach(animateCount);
            if (en.target.hasAttribute("data-count-to")) animateCount(en.target);
            _revealObs.unobserve(en.target);
          }
        }
      },
      { threshold: 0.08, rootMargin: "0px 0px -24px 0px" }
    );
    items.forEach((el) => _revealObs.observe(el));
    counters.forEach((el) => _revealObs.observe(el));

    // Guarantee above-the-fold items never stay faded/invisible on initial paint
    const vh = window.innerHeight || 900;
    items.forEach((el) => {
      const rect = el.getBoundingClientRect();
      if (rect.top < vh * 1.35) el.classList.add("in-view");
    });
    counters.forEach((el) => {
      const rect = el.getBoundingClientRect();
      if (rect.top < vh * 1.35) {
        el.textContent = String(el.dataset.countTo) + (el.dataset.suffix || "");
        el.dataset.counted = "1";
      }
    });
  }

  function bindScrollEffects() {
    if (_scrollBound) return;
    _scrollBound = true;
    let ticking = false;
    const update = () => {
      ticking = false;
      const y = window.scrollY || document.documentElement.scrollTop || 0;
      const docH = Math.max(document.documentElement.scrollHeight - window.innerHeight, 1);
      const pct = Math.min(100, Math.max(0, (y / docH) * 100));
      const bar = document.getElementById("scrollProgress");
      if (bar) bar.style.width = `${pct.toFixed(1)}%`;
      const tb = document.querySelector(".topbar");
      if (tb) tb.classList.toggle("scrolled", y > 10);
      if (effectiveMode() === "full") {
        const shift = Math.min(y * 0.14, 48);
        document.querySelectorAll(".parallax-layer").forEach((el) => {
          el.style.setProperty("--parallax-y", `${shift.toFixed(1)}px`);
        });
      }
    };
    window.addEventListener("scroll", () => {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  function bindInteractiveCards(root) {
    if (!root || effectiveMode() !== "full") return;
    if (!window.matchMedia || !window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;

    root.querySelectorAll(".tilt-card").forEach((card) => {
      card.addEventListener("pointermove", (e) => {
        const r = card.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width;
        const py = (e.clientY - r.top) / r.height;
        card.style.setProperty("--mx", `${(px * 100).toFixed(1)}%`);
        card.style.setProperty("--my", `${(py * 100).toFixed(1)}%`);
        card.style.setProperty("--rx", `${((0.5 - py) * 5.2).toFixed(2)}deg`);
        card.style.setProperty("--ry", `${((px - 0.5) * 5.2).toFixed(2)}deg`);
      });
      card.addEventListener("pointerleave", () => {
        card.style.setProperty("--rx", "0deg");
        card.style.setProperty("--ry", "0deg");
      });
    });

    root.querySelectorAll(".magnetic").forEach((btn) => {
      btn.addEventListener("pointermove", (e) => {
        const r = btn.getBoundingClientRect();
        const dx = (e.clientX - (r.left + r.width / 2)) * 0.14;
        const dy = (e.clientY - (r.top + r.height / 2)) * 0.14;
        btn.style.setProperty("--mag-x", `${dx.toFixed(1)}px`);
        btn.style.setProperty("--mag-y", `${dy.toFixed(1)}px`);
      });
      btn.addEventListener("pointerleave", () => {
        btn.style.setProperty("--mag-x", "0px");
        btn.style.setProperty("--mag-y", "0px");
      });
    });
  }

  // Initialize stored motion preference immediately
  setMode(_mode);

  global.CivicMotion = {
    setMode,
    getMode,
    effectiveMode,
    runPageBurn,
    observeReveals,
    bindScrollEffects,
    bindInteractiveCards,
  };
})(window);
