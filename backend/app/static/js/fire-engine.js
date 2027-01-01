/* ==========================================================================
   CivicSense Access — Real-Time Procedural Fire-Burning Transition Engine
   Layer 1: WebGL GLSL Fragment Shader (5-octave FBM noise burn mask, charred
            paper crust, turbulent dancing flame tongues, heat halo & true
            alpha-cutout reveal of the incoming page underneath).
   Layer 2: Canvas2D Particle Emitter synced to the advancing burn perimeter
            (glowing embers, bright sparks, soft rising smoke, char fragments).
   Fallback: Procedural Canvas2D jagged burn mask when WebGL is unavailable.
   Respects Cinematic Motion (full | balanced | reduced | off), OS reduced
   motion, document visibility, and always bypasses Emergency (112).
   ========================================================================== */
(function (global) {
  let _glCanvas = null;
  let _gl = null;
  let _prog = null;
  let _uniforms = null;
  let _rafId = null;
  let _swapDone = false;
  let _particles = [];
  let _smoke = [];
  let _chars = [];
  let _glFailed = false;

  const VERT_SRC = `
    attribute vec2 aPos;
    varying vec2 vUv;
    void main() {
      vUv = aPos * 0.5 + 0.5;
      gl_Position = vec4(aPos, 0.0, 1.0);
    }
  `;

  const FRAG_SRC = `
    precision highp float;
    varying vec2 vUv;
    uniform vec2 uRes;
    uniform float uProgress;
    uniform float uTime;
    uniform int uOrigin;
    uniform vec3 uPaperColor;

    float hash(vec2 p) {
      p = fract(p * vec2(123.34, 456.21));
      p += dot(p, p + 45.32);
      return fract(p.x * p.y);
    }

    float noise(vec2 p) {
      vec2 i = floor(p);
      vec2 f = fract(p);
      f = f * f * (3.0 - 2.0 * f);
      float a = hash(i);
      float b = hash(i + vec2(1.0, 0.0));
      float c = hash(i + vec2(0.0, 1.0));
      float d = hash(i + vec2(1.0, 1.0));
      return mix(mix(a, b, f.x), mix(c, d, f.x), f.y);
    }

    float fbm(vec2 p) {
      float v = 0.0;
      float amp = 0.52;
      mat2 rot = mat2(0.80, 0.60, -0.60, 0.80);
      for (int i = 0; i < 5; i++) {
        v += amp * noise(p);
        p = rot * p * 2.06;
        amp *= 0.5;
      }
      return v;
    }

    float burnDist(vec2 uv) {
      if (uOrigin == 1) return uv.x;                                       // left -> right
      if (uOrigin == 2) return 1.0 - uv.y;                                 // top -> bottom
      if (uOrigin == 3) return uv.y;                                       // bottom -> top
      if (uOrigin == 4) return length((uv - 0.5) * vec2(uRes.x / max(uRes.y, 1.0), 1.0)) * 0.78; // radial
      if (uOrigin == 5) return (1.0 - uv.x) * 0.72 + uv.y * 0.42;          // bottom-right corner
      return (1.0 - uv.x) * 0.82 + (1.0 - uv.y) * 0.24;                    // right-biased diagonal
    }

    void main() {
      vec2 uv = vUv;
      float aspect = uRes.x / max(uRes.y, 1.0);
      vec2 p = vec2(uv.x * aspect, uv.y);

      // Irregular multi-octave burn edge + upward turbulent flame distortion
      float baseNoise = fbm(p * 3.4 + vec2(0.0, -uTime * 0.22));
      float fineNoise = fbm(p * 11.5 + vec2(uTime * 0.55, -uTime * 1.9));
      float flameWarp = fbm(vec2(p.x * 6.5, p.y * 4.2 - uTime * 3.2));

      float field = burnDist(uv) + (baseNoise - 0.5) * 0.42 + (fineNoise - 0.5) * 0.14;
      float front = uProgress * 1.52 - 0.18;
      float delta = field - front; // < 0: burnt away, ~0: flame edge, > 0: unburnt paper

      // Subtle ceramic paper fiber grain on outgoing sheet
      float grain = (hash(uv * uRes * 0.45) - 0.5) * 0.032;
      vec3 paper = clamp(uPaperColor + grain, 0.0, 1.0);

      // Soft heat-scorch darkening just ahead of the flame (crisp paper edge)
      float scorch = 1.0 - smoothstep(0.012, 0.125, delta);
      vec3 scorchedPaper = mix(paper, vec3(0.20, 0.11, 0.06), scorch * 0.84);

      // Charred carbonized paper crust along the immediate burn perimeter
      float charBand = smoothstep(-0.026, 0.008, delta) * (1.0 - smoothstep(0.008, 0.056, delta));
      vec3 charColor = mix(vec3(0.06, 0.03, 0.02), vec3(0.24, 0.10, 0.05), fineNoise);
      vec3 baseCol = mix(scorchedPaper, charColor, charBand * 0.96);

      // Irregular flame tongues & incandescent ember core
      float flicker = 0.80 + 0.34 * flameWarp;
      float flameEdge = smoothstep(-0.082 * flicker, -0.004, delta) * (1.0 - smoothstep(0.002, 0.052 * flicker, delta));
      float innerCore = smoothstep(-0.018, 0.004, delta) * (1.0 - smoothstep(0.004, 0.022, delta));
      float heatHalo = (1.0 - smoothstep(0.0, 0.18, abs(delta))) * 0.52 * flicker;

      vec3 deepRed = vec3(0.62, 0.12, 0.02);
      vec3 moltenOrange = vec3(0.95, 0.40, 0.06);
      vec3 goldenAmber = vec3(1.00, 0.72, 0.18);
      vec3 hotCore = vec3(1.00, 0.95, 0.74);

      vec3 flameCol = mix(deepRed, moltenOrange, smoothstep(0.0, 0.55, flameEdge * (0.6 + 0.6 * flameWarp)));
      flameCol = mix(flameCol, goldenAmber, smoothstep(0.38, 0.86, flameEdge));
      flameCol = mix(flameCol, hotCore, innerCore * 0.95);

      // Sparse glowing pinholes near the char crust
      float pinhole = step(0.84, fineNoise) * smoothstep(0.0, 0.11, delta) * (1.0 - smoothstep(0.11, 0.16, delta));

      // Combine paper + char + flames + heat halo
      vec3 color = baseCol + vec3(0.95, 0.38, 0.08) * heatHalo * 0.55;
      color = mix(color, flameCol, clamp(flameEdge * 1.15, 0.0, 1.0));
      color += goldenAmber * pinhole * 0.95;

      // True alpha cutout reveals the real incoming screen underneath
      float paperAlpha = smoothstep(-0.018, 0.018, delta);
      float finalAlpha = clamp(max(paperAlpha, flameEdge * 0.96), 0.0, 1.0);
      // Dissolve completely at the very end
      float endFade = 1.0 - smoothstep(0.90, 1.0, uProgress);
      finalAlpha *= endFade;

      if (finalAlpha < 0.01) discard;
      gl_FragColor = vec4(color, finalAlpha);
    }
  `;

  function getThemePaperRgb() {
    const isDark = document.documentElement.getAttribute("data-appearance") === "dark";
    const theme = document.documentElement.getAttribute("data-theme") || "everyday_life";
    if (isDark) return theme === "kids_play" ? [0.13, 0.09, 0.07] : theme === "wonderland" ? [0.09, 0.11, 0.08] : [0.11, 0.09, 0.08];
    if (theme === "kids_play") return [0.98, 0.95, 0.91];
    if (theme === "wonderland") return [0.98, 0.97, 0.94];
    return [0.965, 0.941, 0.910]; // Authentic MynU #F6F0E8 Cream
  }

  function initWebGL(canvas) {
    if (_glFailed) return false;
    if (_gl && _glCanvas === canvas) return true;
    try {
      const gl = canvas.getContext("webgl", { alpha: true, premultipliedAlpha: false, antialias: false });
      if (!gl) { _glFailed = true; return false; }
      const compile = (type, src) => {
        const s = gl.createShader(type);
        gl.shaderSource(s, src);
        gl.compileShader(s);
        if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) {
          gl.deleteShader(s);
          return null;
        }
        return s;
      };
      const vs = compile(gl.VERTEX_SHADER, VERT_SRC);
      const fs = compile(gl.FRAGMENT_SHADER, FRAG_SRC);
      if (!vs || !fs) { _glFailed = true; return false; }
      const prog = gl.createProgram();
      gl.attachShader(prog, vs);
      gl.attachShader(prog, fs);
      gl.linkProgram(prog);
      if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { _glFailed = true; return false; }

      const buf = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, buf);
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
      const loc = gl.getAttribLocation(prog, "aPos");
      gl.enableVertexAttribArray(loc);
      gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);

      gl.enable(gl.BLEND);
      gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);

      _glCanvas = canvas;
      _gl = gl;
      _prog = prog;
      _uniforms = {
        res: gl.getUniformLocation(prog, "uRes"),
        progress: gl.getUniformLocation(prog, "uProgress"),
        time: gl.getUniformLocation(prog, "uTime"),
        origin: gl.getUniformLocation(prog, "uOrigin"),
        paper: gl.getUniformLocation(prog, "uPaperColor"),
      };
      return true;
    } catch (_) {
      _glFailed = true;
      return false;
    }
  }

  function resizeCanvas(canvas, scale = 1) {
    const dpr = Math.min(window.devicePixelRatio || 1, 1.75) * scale;
    const w = Math.max(1, Math.floor(window.innerWidth * dpr));
    const h = Math.max(1, Math.floor(window.innerHeight * dpr));
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
    }
    return { w, h, cssW: window.innerWidth, cssH: window.innerHeight, dpr };
  }

  function originToInt(origin) {
    return ({ right: 0, left: 1, top: 2, bottom: 3, radial: 4, corner: 5 })[origin] ?? 0;
  }

  // Exact inverse of GLSL burnDist() so embers, smoke & char spawn right on the flame crest
  function sampleEdgePoint(progress, originIdx, w, h) {
    const t = Math.random();
    const front = progress * 1.52 - 0.18;
    const jitter = (Math.random() - 0.5) * 42 + Math.sin(t * 16 + progress * 11) * 18;
    if (originIdx === 1) {
      return { x: Math.max(0, Math.min(w, front * w + jitter)), y: t * h };
    }
    if (originIdx === 2) {
      // GLSL: 1 - uv.y = front => Canvas2D ny = front
      return { x: t * w, y: Math.max(0, Math.min(h, front * h + jitter)) };
    }
    if (originIdx === 3) {
      // GLSL: uv.y = front => Canvas2D ny = 1 - front
      return { x: t * w, y: Math.max(0, Math.min(h, (1 - front) * h + jitter)) };
    }
    if (originIdx === 4) {
      const ang = Math.random() * Math.PI * 2;
      const rad = Math.max(0, front / 0.78) * h;
      return { x: w * 0.5 + Math.cos(ang) * rad, y: h * 0.5 + Math.sin(ang) * rad };
    }
    if (originIdx === 5) {
      // GLSL: (1 - ux)*0.72 + uy*0.42 = front; Canvas2D ny = 1 - uy => uy = 1 - ny
      const nx = 1 - (front - (1 - t) * 0.42) / 0.72;
      return { x: nx * w + jitter, y: t * h };
    }
    // origin 0 (right-biased diagonal): (1 - ux)*0.82 + ny*0.24 = front
    const nx = 1 - (front - t * 0.24) / 0.82;
    return { x: nx * w + jitter, y: t * h };
  }

  function emitParticles(progress, originIdx, w, h, density) {
    const emberTarget = Math.round(density * 38);
    if (progress > 0.04 && progress < 0.88 && _particles.length < emberTarget) {
      for (let k = 0; k < Math.ceil(density * 3); k++) {
        const pt = sampleEdgePoint(progress, originIdx, w, h);
        _particles.push({
          x: pt.x, y: pt.y,
          vx: (Math.random() - 0.65) * 2.2,
          vy: -1.1 - Math.random() * 2.8,
          r: 1.2 + Math.random() * 2.8,
          life: 1.0,
          decay: 0.018 + Math.random() * 0.025,
          spark: Math.random() > 0.78,
        });
      }
    }
    if (progress > 0.08 && progress < 0.84 && _smoke.length < Math.round(density * 14)) {
      const pt = sampleEdgePoint(progress, originIdx, w, h);
      _smoke.push({
        x: pt.x + (Math.random() - 0.5) * 24,
        y: pt.y - 10,
        vx: (Math.random() - 0.55) * 0.7,
        vy: -0.6 - Math.random() * 0.9,
        r: 18 + Math.random() * 28,
        life: 0.52,
        decay: 0.008 + Math.random() * 0.006,
      });
    }
    if (progress > 0.14 && progress < 0.86 && _chars.length < Math.round(density * 12)) {
      const pt = sampleEdgePoint(progress, originIdx, w, h);
      _chars.push({
        x: pt.x, y: pt.y,
        vx: (Math.random() - 0.5) * 1.4,
        vy: 0.8 + Math.random() * 1.9,
        w: 4 + Math.random() * 6,
        h: 3 + Math.random() * 4,
        rot: Math.random() * Math.PI,
        vrot: (Math.random() - 0.5) * 0.22,
        life: 0.9,
        decay: 0.016,
      });
    }
  }

  function stepParticles(ctx, w, h) {
    ctx.clearRect(0, 0, w, h);

    // 1. Soft rising smoke puffs
    for (let i = _smoke.length - 1; i >= 0; i--) {
      const s = _smoke[i];
      s.x += s.vx; s.y += s.vy; s.r += 0.45; s.life -= s.decay;
      if (s.life <= 0) { _smoke.splice(i, 1); continue; }
      const g = ctx.createRadialGradient(s.x, s.y, 0, s.x, s.y, s.r);
      g.addColorStop(0, `rgba(42, 34, 29, ${s.life * 0.34})`);
      g.addColorStop(1, "rgba(42, 34, 29, 0)");
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2); ctx.fill();
    }

    // 2. Tumbling dark char fragments
    for (let i = _chars.length - 1; i >= 0; i--) {
      const c = _chars[i];
      c.x += c.vx; c.y += c.vy; c.rot += c.vrot; c.life -= c.decay;
      if (c.life <= 0) { _chars.splice(i, 1); continue; }
      ctx.save();
      ctx.translate(c.x, c.y); ctx.rotate(c.rot);
      ctx.fillStyle = `rgba(28, 17, 12, ${c.life * 0.85})`;
      ctx.fillRect(-c.w / 2, -c.h / 2, c.w, c.h);
      ctx.restore();
    }

    // 3. Glowing embers & bright sparks
    for (let i = _particles.length - 1; i >= 0; i--) {
      const p = _particles[i];
      p.x += p.vx + Math.sin(p.y * 0.04) * 0.45;
      p.y += p.vy;
      p.life -= p.decay;
      if (p.life <= 0) { _particles.splice(i, 1); continue; }
      const g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * (p.spark ? 3.2 : 2.5));
      g.addColorStop(0, p.spark ? `rgba(255, 250, 210, ${p.life})` : `rgba(255, 224, 130, ${p.life * 0.95})`);
      g.addColorStop(0.45, `rgba(240, 118, 22, ${p.life * 0.65})`);
      g.addColorStop(1, "rgba(180, 40, 10, 0)");
      ctx.fillStyle = g;
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r * (p.spark ? 3.2 : 2.5), 0, Math.PI * 2); ctx.fill();
    }
  }

  // Fallback procedural Canvas2D jagged burn front (used when WebGL unavailable)
  function drawCanvas2DFallback(ctx, w, h, progress, timeSec) {
    const rgb = getThemePaperRgb().map((v) => Math.round(v * 255));
    const frontX = w * (1.12 - progress * 1.32);

    ctx.clearRect(0, 0, w, h);
    ctx.save();
    ctx.beginPath();
    ctx.moveTo(0, 0);
    for (let y = 0; y <= h; y += 16) {
      const wave = Math.sin(y * 0.018 + timeSec * 4) * 28 + Math.sin(y * 0.055 - timeSec * 6.5) * 14;
      const edgeX = frontX + (y / h - 0.5) * w * 0.22 + wave;
      ctx.lineTo(edgeX, y);
    }
    ctx.lineTo(0, h);
    ctx.closePath();
    ctx.fillStyle = `rgba(${rgb[0]}, ${rgb[1]}, ${rgb[2]}, ${Math.max(0, 1 - Math.max(0, (progress - 0.88) / 0.12))})`;
    ctx.fill();

    // Glowing charred + amber + core edge strokes
    ctx.lineWidth = 22; ctx.strokeStyle = "rgba(38, 20, 12, 0.88)"; ctx.stroke();
    ctx.lineWidth = 11; ctx.strokeStyle = "rgba(217, 88, 20, 0.92)"; ctx.stroke();
    ctx.lineWidth = 4;  ctx.strokeStyle = "rgba(255, 240, 175, 0.96)"; ctx.stroke();
    ctx.restore();
  }

  function renderWebGL(glCanvas, progress, timeSec, originIdx) {
    const { w, h } = resizeCanvas(glCanvas, 0.85);
    _gl.viewport(0, 0, w, h);
    _gl.clearColor(0, 0, 0, 0);
    _gl.clear(_gl.COLOR_BUFFER_BIT);
    _gl.useProgram(_prog);
    const rgb = getThemePaperRgb();
    _gl.uniform2f(_uniforms.res, w, h);
    _gl.uniform1f(_uniforms.progress, progress);
    _gl.uniform1f(_uniforms.time, timeSec);
    _gl.uniform1i(_uniforms.origin, originIdx);
    _gl.uniform3f(_uniforms.paper, rgb[0], rgb[1], rgb[2]);
    _gl.drawArrays(_gl.TRIANGLE_STRIP, 0, 4);
  }

  function run(onSwap, opts = {}) {
    const layer = document.getElementById("pageBurnLayer");
    const glCanvas = document.getElementById("pageBurnWebgl");
    const fxCanvas = document.getElementById("pageBurnEmbers");
    if (!layer || !fxCanvas) { if (typeof onSwap === "function") onSwap(); return; }

    if (_rafId) { cancelAnimationFrame(_rafId); _rafId = null; }
    _particles = []; _smoke = []; _chars = []; _swapDone = false;

    const mode = opts.mode || "full";
    const duration = opts.durationMs || (mode === "full" ? 1180 : 760);
    const density = mode === "full" ? 1.0 : 0.45;
    const originIdx = originToInt(opts.origin || "right");

    const useGL = glCanvas && initWebGL(glCanvas);
    if (glCanvas) glCanvas.style.display = useGL ? "block" : "none";
    layer.classList.add("active");

    const fxCtx = fxCanvas.getContext("2d");
    const start = performance.now();

    function frame(now) {
      const elapsed = now - start;
      const p = Math.min(elapsed / duration, 1);
      const timeSec = elapsed * 0.001;
      const { cssW, cssH, dpr } = resizeCanvas(fxCanvas, 1);
      if (fxCtx) fxCtx.setTransform(dpr, 0, 0, dpr, 0, 0);

      // Swap real DOM screen behind the advancing fire curtain
      if (!_swapDone && p >= 0.24) {
        _swapDone = true;
        if (typeof onSwap === "function") onSwap();
      }

      if (useGL) {
        renderWebGL(glCanvas, p, timeSec, originIdx);
        if (fxCtx) { emitParticles(p, originIdx, cssW, cssH, density); stepParticles(fxCtx, cssW, cssH); }
      } else if (fxCtx) {
        drawCanvas2DFallback(fxCtx, cssW, cssH, p, timeSec);
        emitParticles(p, originIdx, cssW, cssH, density * 0.65);
      }

      if (p < 1 || _particles.length > 0 || _smoke.length > 0) {
        _rafId = requestAnimationFrame(frame);
      } else {
        layer.classList.remove("active");
        if (fxCtx) fxCtx.clearRect(0, 0, cssW, cssH);
        if (useGL) { _gl.clearColor(0, 0, 0, 0); _gl.clear(_gl.COLOR_BUFFER_BIT); }
        _rafId = null;
      }
    }
    _rafId = requestAnimationFrame(frame);
  }

  // QA helper: render a deterministic mid-burn frame for visual screenshot inspection
  function renderFrozenFrame(progress = 0.48, origin = "right") {
    const layer = document.getElementById("pageBurnLayer");
    const glCanvas = document.getElementById("pageBurnWebgl");
    const fxCanvas = document.getElementById("pageBurnEmbers");
    if (!layer || !fxCanvas) return false;
    layer.classList.add("active");
    const originIdx = originToInt(origin);
    const useGL = glCanvas && initWebGL(glCanvas);
    if (glCanvas) glCanvas.style.display = useGL ? "block" : "none";
    const fxCtx = fxCanvas.getContext("2d");
    const { cssW, cssH, dpr } = resizeCanvas(fxCanvas, 1);
    if (fxCtx) fxCtx.setTransform(dpr, 0, 0, dpr, 0, 0);

    _particles = []; _smoke = []; _chars = [];
    for (let i = 0; i < 42; i++) emitParticles(progress, originIdx, cssW, cssH, 1.4);
    if (useGL) {
      renderWebGL(glCanvas, progress, 1.35, originIdx);
      if (fxCtx) stepParticles(fxCtx, cssW, cssH);
    } else if (fxCtx) {
      drawCanvas2DFallback(fxCtx, cssW, cssH, progress, 1.35);
    }
    return useGL ? "webgl" : "canvas2d";
  }

  global.CivicFireEngine = { run, renderFrozenFrame };
})(window);
