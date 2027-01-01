/* ==========================================================================
   CivicSense Access — Central Advanced Motion Engine
   Integrates:
     - CivicFireEngine (WebGL FBM procedural fire-burning page transition)
     - FloatingElementsController (ambient ceramic drift + pointer parallax)
     - ScrollRevealController (IntersectionObserver + clamped KPI count-ups)
     - ParallaxController (scroll progress hairline + gentle depth shift)
     - CardMotionController (3D desktop tilt + light sweep + magnetic CTAs)
   Pauses off-screen/hidden tabs; respects Full | Balanced | Reduced | Off
   and OS prefers-reduced-motion: reduce.
   ========================================================================== */
(function (global) {
  let _mode = localStorage.getItem("cs_cinematic_motion") || "full";
  let _revealObs = null;
  let _scrollBound = false;
  let _pointerBound = false;
  let _burnIdx = 0;
  const _origins = ["right", "corner", "left", "top"];

  const prefersReduced = () =>
    Boolean(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

  function effectiveMode() {
    if (prefersReduced()) return "reduced";
    if (document.documentElement.getAttribute("data-reduced-motion") === "true") return "reduced";
    if (document.hidden) return "off";
    return _mode;
  }

  function setMode(mode) {
    const valid = ["full", "balanced", "reduced", "off"];
    _mode = valid.includes(mode) ? mode : "full";
    localStorage.setItem("cs_cinematic_motion", _mode);
    document.documentElement.setAttribute("data-motion", _mode);
  }

  function getMode() { return _mode; }

  function runPageBurn(onSwap, options = {}) {
    const mode = options.forceInstant ? "off" : effectiveMode();
    const main = document.getElementById("mainContent");

    if (mode === "off") {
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

    const origin = options.origin || _origins[(_burnIdx++) % _origins.length];
    if (global.CivicFireEngine && typeof global.CivicFireEngine.run === "function") {
      global.CivicFireEngine.run(() => {
        if (typeof onSwap === "function") onSwap();
        if (main) {
          main.classList.remove("page-enter", "page-enter-fade");
          void main.offsetWidth;
          main.classList.add("page-enter");
        }
      }, { mode, origin, durationMs: options.durationMs });
      return;
    }

    if (typeof onSwap === "function") onSwap();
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
    const dur = 540;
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
      if (el.getBoundingClientRect().top < vh * 1.35) el.classList.add("in-view");
    });
    counters.forEach((el) => {
      if (el.getBoundingClientRect().top < vh * 1.35) {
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

    // Pointer-responsive subtle ambient floating layer (desktop hover only)
    if (!_pointerBound && window.matchMedia && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
      _pointerBound = true;
      window.addEventListener("pointermove", (e) => {
        if (effectiveMode() !== "full") return;
        const nx = (e.clientX / Math.max(window.innerWidth, 1)) - 0.5;
        const ny = (e.clientY / Math.max(window.innerHeight, 1)) - 0.5;
        document.querySelectorAll(".float-orb").forEach((orb, idx) => {
          const depth = (idx + 1) * 10;
          orb.style.setProperty("--fx", `${(-nx * depth).toFixed(1)}px`);
          orb.style.setProperty("--fy", `${(-ny * depth).toFixed(1)}px`);
        });
      }, { passive: true });
    }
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
        card.style.setProperty("--rx", `${((0.5 - py) * 5.0).toFixed(2)}deg`);
        card.style.setProperty("--ry", `${((px - 0.5) * 5.0).toFixed(2)}deg`);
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

  document.addEventListener("visibilitychange", () => {
    document.documentElement.classList.toggle("cs-paused", document.hidden);
  });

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
