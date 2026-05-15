import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Pythagorean tree", layout="wide")

st.markdown(
    """
    <style>
      .stApp { background: #000; }
      header[data-testid="stHeader"] { display: none; }
      [data-testid="stToolbar"] { display: none; }
      .block-container { padding-top: 0.5rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

W, H = 1400, 950

html = """
<div id="root">
  <div id="treeArea">
    <svg id="svg" viewBox="0 0 __W__ __H__"
         xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid meet">
      <g id="content"></g>
    </svg>
  </div>
  <div id="controlPanel">
    <header class="panel-head">
      <h1 class="panel-title">Pythagorean tree</h1>
      <p class="panel-sub">Pick a preset to start, then tweak.</p>
    </header>

    <section>
      <div class="kicker">presets</div>
      <div id="presets" class="preset-grid"></div>
    </section>

    <section>
      <div class="kicker">palette</div>
      <div id="themes"></div>
      <div id="customPickers">
        <div class="custom-picker">
          <input type="color" id="cc0" value="#2a1810">
          <span>trunk</span>
        </div>
        <div class="custom-picker">
          <input type="color" id="cc1" value="#8a480f">
          <span>mid</span>
        </div>
        <div class="custom-picker">
          <input type="color" id="cc2" value="#12b522">
          <span>tip</span>
        </div>
      </div>
    </section>

    <section class="primary">
      <div class="srow primary-row">
        <span class="icon-slot">
          <svg viewBox="0 0 28 28" class="icon-svg" id="icon-theta">
            <path id="thetaTri" d="M3 25 L25 25 L15.9 14.2 Z" fill="none" stroke="currentColor" stroke-width="1.4"/>
            <path id="thetaArc" d="M8 25 A 5 5 0 0 0 6.83 21.79" fill="none" stroke="var(--accent)" stroke-width="1.6"/>
          </svg>
        </span>
        <span class="slbl"><span class="slbl-name">angle θ</span> <span class="slbl-val" id="val">40</span>°</span>
        <input id="slider" type="range" min="1" max="45" value="40" step="1">
      </div>
      <div class="srow primary-row">
        <span class="icon-slot">
          <svg viewBox="0 0 28 28" class="icon-svg">
            <g id="tiersIconG"></g>
          </svg>
        </span>
        <span class="slbl"><span class="slbl-name">tiers</span> <span class="slbl-val" id="tval">12</span></span>
        <input id="tslider" type="range" min="1" max="14" value="12" step="1">
      </div>
      <div class="srow primary-row ratio-row">
        <span class="icon-slot">
          <svg viewBox="0 0 28 28" class="icon-svg">
            <rect id="ratioRect" x="6" y="3" width="16" height="22" fill="none" stroke="var(--accent)" stroke-width="1.4"/>
          </svg>
        </span>
        <span class="slbl"><span class="slbl-name">thickness</span> <span class="slbl-val" id="rval">1.00</span></span>
        <div class="ratio-stack">
          <div class="ratio-track">
            <input id="rslider" type="range" min="0" max="100" value="50" step="1">
          </div>
          <div class="ratio-ends"><span>thin</span><span>square</span><span>thick</span></div>
        </div>
      </div>
      <div class="srow primary-row">
        <span class="icon-slot">
          <svg viewBox="0 0 28 28" class="icon-svg">
            <path d="M3 25 H25 M3 25 V3" fill="none" stroke="currentColor" stroke-width="1" opacity="0.35"/>
            <path id="gammaPath" d="M3 25 L25 3" fill="none" stroke="var(--accent)" stroke-width="1.6"/>
          </svg>
        </span>
        <span class="slbl"><span class="slbl-name">color shift</span> <span class="slbl-val" id="gval">1.40</span></span>
        <input id="gslider" type="range" min="0" max="1000" value="605" step="1">
      </div>
      <div class="action-row">
        <button id="rand" class="btn-big">randomize branching</button>
        <button id="export" class="btn-big btn-ghost">export</button>
        <span id="exportPicker">
          <span class="aspect-lbl">aspect</span>
          <button data-aspect="16:9" class="btn-pill">landscape</button>
          <button data-aspect="9:16" class="btn-pill">portrait</button>
          <button data-aspect="cancel" class="btn-pill ghost">cancel</button>
        </span>
      </div>
    </section>

    <details class="accordion">
      <summary><span class="kicker">other settings</span> <span class="hint">stopping rule · triangle fill</span></summary>
      <div class="accordion-body">
        <div class="limit-control">
          <span class="kicker limit-lbl">stop at</span>
          <button id="limit" class="modebtn">tier count</button>
        </div>
        <div class="srow" data-limit="size">
          <span class="icon-slot">
            <svg viewBox="0 0 28 28" class="icon-svg">
              <rect x="3" y="3" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.3"/>
              <rect x="21" y="21" width="4" height="4" fill="var(--accent)"/>
            </svg>
          </span>
          <span class="slbl"><span class="slbl-name">min size</span> <span class="slbl-val" id="mval">4</span>px</span>
          <input id="mslider" type="range" min="2" max="20" value="4" step="1">
        </div>
        <div class="limit-control">
          <span class="kicker limit-lbl">triangle color</span>
          <button id="tri" class="modebtn">match</button>
        </div>
      </div>
    </details>
  </div>
</div>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,200..700;1,9..144,200..600&family=Inter+Tight:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

  :root {
    --bg: #000;
    --surface: #0d0e11;
    --surface-2: #181a1f;
    --border: #23262d;
    --border-soft: #181a1f;
    --text: #ececed;
    --muted: #8b8d94;
    --muted-2: #6a6c72;
    --accent: #d68a3f;
    --accent-hover: #e69b50;
    --accent-soft: rgba(214, 138, 63, 0.12);
    --radius: 10px;
    --radius-sm: 8px;
  }
  * { box-sizing: border-box; }
  #root {
    display: flex; flex-direction: row; gap: 42px; align-items: flex-start;
    background: var(--bg); color: var(--text);
    font-family: 'Inter Tight', system-ui, sans-serif;
    font-feature-settings: 'ss01', 'cv11';
    -webkit-font-smoothing: antialiased;
    font-size: 16px;
  }
  #treeArea { flex: 1; min-width: 0; }
  #svg { background: #000; width: 100%; height: __H__px; display: block; }

  #controlPanel {
    flex: 0 0 500px;
    display: flex; flex-direction: column; gap: 34px;
    padding: 6px 4px 4px 0;
  }

  /* Title */
  .panel-head { display: flex; flex-direction: column; gap: 8px; margin-bottom: 4px; }
  .panel-title {
    font-family: 'Fraunces', serif;
    font-weight: 300;
    font-size: 46px;
    letter-spacing: -0.025em;
    line-height: 0.95;
    margin: 0;
    color: var(--text);
  }
  .panel-sub {
    font-size: 15px;
    color: var(--muted);
    margin: 0;
    letter-spacing: -0.005em;
  }

  /* Sections */
  section { display: flex; flex-direction: column; gap: 14px; }
  .kicker {
    font-family: 'JetBrains Mono', monospace;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.22em;
    color: var(--muted-2);
    font-weight: 500;
  }

  /* Presets */
  .preset-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
  }
  .preset-btn {
    background: var(--surface);
    border: 1px solid var(--border-soft);
    border-radius: var(--radius-sm);
    padding: 10px 10px 11px;
    cursor: pointer;
    display: flex; flex-direction: column; gap: 8px;
    transition: border-color 0.15s, background 0.15s;
    color: var(--text);
    font: inherit;
  }
  .preset-btn:hover { border-color: var(--border); background: var(--surface-2); }
  .preset-btn.on {
    border-color: var(--accent);
    background: var(--accent-soft);
  }
  .preset-thumb {
    aspect-ratio: 1 / 1;
    background: #000;
    border-radius: 6px;
    overflow: hidden;
  }
  .preset-thumb svg { display: block; width: 100%; height: 100%; }
  .preset-name {
    font-size: 13px;
    letter-spacing: -0.005em;
    text-align: center;
    color: var(--text);
    font-weight: 500;
  }

  /* Sliders */
  .srow { display: flex; align-items: center; gap: 14px; }
  .icon-slot {
    display: inline-flex; align-items: center; justify-content: center;
    width: 32px; height: 32px;
    color: var(--muted-2);
    flex-shrink: 0;
  }
  .icon-svg { width: 26px; height: 26px; display: block; }
  .slbl {
    font-family: 'Inter Tight', sans-serif;
    font-size: 14px;
    min-width: 8em;
    color: var(--muted);
    font-variant-numeric: tabular-nums;
    letter-spacing: -0.005em;
    white-space: nowrap;
    display: flex; align-items: baseline; gap: 7px;
  }
  .slbl-name { color: var(--muted); }
  .slbl-val { color: var(--text); font-weight: 500;
              font-family: 'JetBrains Mono', monospace; font-size: 13px; }
  .srow.primary-row { gap: 16px; }
  .srow.primary-row .slbl-name { font-size: 15px; color: var(--text); font-weight: 500; }
  .srow.primary-row .slbl-val { font-size: 15px; }
  .srow.primary-row .slbl { min-width: 8.5em; }
  input[type=range] {
    flex: 1; min-width: 0;
    -webkit-appearance: none; appearance: none;
    height: 26px; background: transparent; margin: 0;
    cursor: ew-resize;
  }
  input[type=range]::-webkit-slider-runnable-track {
    height: 2px; background: var(--border); border-radius: 1px;
  }
  input[type=range]::-webkit-slider-thumb {
    -webkit-appearance: none; appearance: none;
    width: 18px; height: 18px; margin-top: -8px;
    background: var(--accent); border: none; border-radius: 50%;
    box-shadow: 0 0 0 4px rgba(0,0,0,0);
    transition: box-shadow 0.15s, background 0.15s;
  }
  input[type=range]:hover::-webkit-slider-thumb { background: var(--accent-hover); box-shadow: 0 0 0 6px var(--accent-soft); }
  input[type=range]::-moz-range-track { height: 2px; background: var(--border); border: none; border-radius: 1px; }
  input[type=range]::-moz-range-thumb {
    width: 18px; height: 18px; background: var(--accent);
    border: none; border-radius: 50%;
    transition: background 0.15s;
  }
  input[type=range]:hover::-moz-range-thumb { background: var(--accent-hover); }

  /* Ratio slider center notch */
  .ratio-track {
    position: relative; flex: 1; min-width: 0;
    display: flex; align-items: center;
  }
  .ratio-track input[type=range] { width: 100%; }
  .ratio-track::before {
    content: ''; position: absolute; left: 50%; top: 50%;
    transform: translate(-50%, -50%);
    width: 2px; height: 12px; background: var(--muted-2); border-radius: 1px;
    pointer-events: none;
  }
  .ratio-ends {
    display: flex; justify-content: space-between;
    font-family: 'JetBrains Mono', monospace;
    font-size: 9.5px; color: var(--muted-2);
    text-transform: uppercase; letter-spacing: 0.1em;
    margin-top: 2px;
  }
  .ratio-row { flex-wrap: wrap; gap: 10px 14px; }
  .ratio-row .ratio-stack { flex: 1; min-width: 0; display: flex; flex-direction: column; }

  /* Themes */
  #themes { display: flex; flex-wrap: wrap; gap: 8px; }
  #customPickers { display: none; gap: 14px; margin-top: 12px; }
  #customPickers.active { display: flex; }
  .custom-picker { display: flex; flex-direction: column; align-items: center; gap: 5px; }
  .custom-picker input[type=color] {
    width: 56px; height: 56px;
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    cursor: pointer;
    padding: 0; background: transparent;
  }
  .custom-picker input[type=color]::-webkit-color-swatch-wrapper { padding: 3px; }
  .custom-picker input[type=color]::-webkit-color-swatch { border: none; border-radius: 5px; }
  .custom-picker span {
    font-size: 10px; color: var(--muted);
    font-family: 'JetBrains Mono', monospace;
    text-transform: uppercase; letter-spacing: 0.08em;
  }
  .theme-btn {
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border-soft);
    border-radius: 999px;
    padding: 5px 12px 5px 7px;
    font: inherit; font-size: 12px;
    cursor: pointer;
    display: inline-flex; align-items: center; gap: 8px;
    transition: border-color 0.15s, color 0.15s, background 0.15s;
    letter-spacing: -0.005em;
  }
  .theme-swatch {
    display: inline-block;
    width: 24px; height: 10px;
    border-radius: 999px;
    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.06);
  }
  .theme-btn:hover { border-color: var(--border); background: var(--surface-2); }
  .theme-btn.on { border-color: var(--accent); color: var(--accent); background: var(--accent-soft); }

  /* Actions */
  .action-row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
  .btn-big {
    background: var(--accent);
    color: #000;
    border: none;
    border-radius: var(--radius-sm);
    padding: 10px 18px;
    font: inherit; font-size: 13px; font-weight: 500;
    cursor: pointer;
    letter-spacing: -0.005em;
    transition: background 0.15s, color 0.15s;
  }
  .btn-big:hover { background: var(--accent-hover); }
  .btn-big.btn-ghost {
    background: transparent; color: var(--text);
    border: 1px solid var(--border);
  }
  .btn-big.btn-ghost:hover { background: var(--surface-2); border-color: var(--accent); color: var(--accent); }
  .btn-pill {
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 6px 12px;
    font: inherit; font-size: 11.5px;
    cursor: pointer;
  }
  .btn-pill:hover { background: var(--surface-2); border-color: var(--accent); color: var(--accent); }
  .btn-pill.ghost { color: var(--muted); border-color: var(--border-soft); }
  .btn-pill.ghost:hover { color: var(--text); }
  #exportPicker { display: none; gap: 8px; align-items: center; }
  .aspect-lbl {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px; color: var(--muted);
    text-transform: uppercase; letter-spacing: 0.1em;
  }

  /* Accordion */
  .accordion {
    border-top: 1px solid var(--border-soft);
    padding-top: 14px;
  }
  .accordion > summary {
    list-style: none;
    cursor: pointer;
    display: flex; align-items: baseline; gap: 12px;
    padding: 4px 0;
    user-select: none;
    transition: color 0.15s;
  }
  .accordion > summary::-webkit-details-marker { display: none; }
  .accordion > summary::after {
    content: '+';
    margin-left: auto;
    font-family: 'JetBrains Mono', monospace;
    font-size: 16px;
    color: var(--muted);
    transition: transform 0.2s, color 0.15s;
  }
  .accordion[open] > summary::after {
    content: '−';
    color: var(--accent);
  }
  .accordion > summary:hover .kicker { color: var(--text); }
  .accordion > summary .hint {
    font-family: 'Inter Tight', sans-serif;
    font-size: 11.5px;
    color: var(--muted-2);
    font-style: italic;
    letter-spacing: -0.005em;
  }
  .accordion-body {
    padding-top: 14px;
    display: flex; flex-direction: column; gap: 12px;
  }
  .btn-row { flex-direction: row; flex-wrap: wrap; gap: 6px; }

  /* Limit toggle row inside geometry */
  .limit-control {
    display: flex; align-items: center; gap: 12px;
    padding: 2px 0;
  }
  .limit-lbl { color: var(--muted); }
  .srow[data-limit] { display: none; }
  .srow[data-limit].active { display: flex; }

  /* Mode buttons */
  .modebtn {
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 7px 12px;
    font: inherit; font-size: 12px;
    letter-spacing: -0.005em;
    cursor: pointer;
    transition: background 0.12s, border-color 0.12s, color 0.12s;
    white-space: nowrap;
  }
  .modebtn:hover { background: var(--surface-2); border-color: var(--accent); color: var(--accent); }

  /* Tree interaction */
  #content g { cursor: pointer; }
  #content g:hover polygon { filter: brightness(1.45); }
</style>
<script>
  const THEMES = {
    default: {
      label: "default",
      bg: "#000",
      triFill: "#000",
      stroke: "#e5f5dc",
      accent: "#b76114",
      colors: ["#471100","#652002","#873507","#ae4c0d","#b76114",
               "#906f1c","#677323","#3e7029","#4c8e4e","#5ec56e",
               "#4ec76b","#44d56b","#3be36b","#34f06b","#2dfb6b"],
    },
    sakura: {
      label: "sakura",
      bg: "#000",
      triFill: "#000",
      stroke: "#fff5fa",
      accent: "#d49aa3",
      colors: ["#3a2018","#4e2a1f","#663626","#80442f","#9a4849",
               "#b25564","#cb627f","#e26b97","#f176a8","#f78ab9",
               "#fba3ca","#fdc0d7","#fed8e2","#ffe8ec","#ffffff"],
    },
  };

  // Custom palette: user picks 3 colors, palette is interpolated between them.
  let customColors = ['#2a1810', '#8a480f', '#12b522'];
  function hexToRgb(h) {
    const n = parseInt(h.slice(1), 16);
    return [(n >> 16) & 0xff, (n >> 8) & 0xff, n & 0xff];
  }
  function rgbToHex(r, g, b) {
    return '#' + [r, g, b].map(x => Math.round(Math.max(0, Math.min(255, x))).toString(16).padStart(2, '0')).join('');
  }
  function lerpColor(a, b, t) {
    const [ar, ag, ab] = hexToRgb(a);
    const [br, bg, bb] = hexToRgb(b);
    return rgbToHex(ar + (br - ar) * t, ag + (bg - ag) * t, ab + (bb - ab) * t);
  }
  function buildCustomPalette() {
    const N = 15, mid = Math.floor(N / 2);  // = 7
    const out = [];
    for (let i = 0; i < N; i++) {
      if (i <= mid) out.push(lerpColor(customColors[0], customColors[1], i / mid));
      else out.push(lerpColor(customColors[1], customColors[2], (i - mid) / (N - 1 - mid)));
    }
    return out;
  }
  THEMES.custom = {
    label: 'custom',
    bg: '#000',
    triFill: '#000',
    stroke: '#ffffff',
    colors: buildCustomPalette(),
  };
  let theme = THEMES.default;

  const ORIENT_MAX_DEPTH = 13;        // size of the orient toggle grid (tiers 2..14)
  const HARD_DEPTH_CAP   = 60;        // absolute safety cap on recursion
  let tierLimit = 11;                 // depth cap when limitMode === 'tier'
  const L = 250;

  const root    = document.getElementById('root');
  const svg     = document.getElementById('svg');
  const slider  = document.getElementById('slider');
  const tslider = document.getElementById('tslider');
  const gslider = document.getElementById('gslider');
  const mslider = document.getElementById('mslider');
  const rslider = document.getElementById('rslider');
  const valEl   = document.getElementById('val');
  const tvalEl  = document.getElementById('tval');
  const gvalEl  = document.getElementById('gval');
  const mvalEl  = document.getElementById('mval');
  const rvalEl  = document.getElementById('rval');
  const contentG = document.getElementById('content');
  const themesEl = document.getElementById('themes');

  function applyTheme(name) {
    theme = THEMES[name];
    root.style.background = theme.bg;
    svg.style.background  = theme.bg;
    themesEl.querySelectorAll('.theme-btn').forEach(b => {
      b.classList.toggle('on', b.dataset.name === name);
    });
    const cp = document.getElementById('customPickers');
    if (cp) cp.classList.toggle('active', name === 'custom');
  }
  function updateCustomSwatch() {
    const btn = themesEl.querySelector('[data-name="custom"]');
    if (!btn) return;
    const sw = btn.querySelector('.theme-swatch');
    if (sw) sw.style.background = `linear-gradient(to right, ${customColors[0]} 0%, ${customColors[1]} 50%, ${customColors[2]} 100%)`;
  }
  for (const name of Object.keys(THEMES)) {
    const b = document.createElement('button');
    b.className = 'theme-btn';
    b.dataset.name = name;
    const cols = THEMES[name].colors;
    const mid = Math.floor(cols.length / 2);
    const swatch = `linear-gradient(to right, ${cols[0]} 0%, ${cols[mid]} 50%, ${cols[cols.length - 1]} 100%)`;
    b.innerHTML = `<span class="theme-swatch" style="background:${swatch}"></span><span>${THEMES[name].label}</span>`;
    b.addEventListener('click', () => { applyTheme(name); update(); });
    themesEl.appendChild(b);
  }
  updateCustomSwatch();

  // Custom color pickers
  ['cc0', 'cc1', 'cc2'].forEach((id, idx) => {
    const inp = document.getElementById(id);
    if (!inp) return;
    inp.addEventListener('input', () => {
      customColors[idx] = inp.value;
      THEMES.custom.colors = buildCustomPalette();
      updateCustomSwatch();
      if (theme === THEMES.custom) update();
    });
  });

  // Presets ---------------------------------------------------------------
  const PRESETS = [
    { name: 'Classic',  theta: 40, tiers: 11, ratio: 1.25, gamma: 1.4, theme: 'default', orient: 'default', rootL: true  },
    { name: 'Sakura',   theta: 36, tiers: 13, ratio: 1.4286, gamma: 0.79, theme: 'sakura', orient: 'default', rootL: true },
    { name: 'Symmetrical', theta: 45, tiers: 11, ratio: 1.00, gamma: 3.0, theme: 'default', orient: 'default', rootL: true },
    { name: 'Tall',     theta: 36, tiers: 12, ratio: 5, gamma: 2, theme: 'sakura', orient: 'seed:7', rootL: true },
  ];

  function seededRand(seed) { let s = seed; return () => { s = (s * 9301 + 49297) % 233280; return s / 233280; }; }
  function orientForPreset(p) {
    const o = [];
    for (let d = 0; d <= ORIENT_MAX_DEPTH; d++) o.push({ L: false, R: true });
    if (p.orient === 'default') return o;
    if (typeof p.orient === 'string' && p.orient.startsWith('seed:')) {
      const r = seededRand(+p.orient.slice(5));
      for (let d = 1; d <= ORIENT_MAX_DEPTH; d++) { o[d].L = r() < 0.5; o[d].R = r() < 0.5; }
    }
    return o;
  }

  // Mini tree-render for preset thumbnails: traces the recursion using preset params,
  // computes bbox, returns a centered/fitted SVG string.
  function buildPresetSvg(p) {
    const theta = p.theta * Math.PI / 180;
    const cT = Math.cos(theta), sT = Math.sin(theta);
    const ratio = p.ratio;
    const tierCap = Math.min(p.tiers - 1, 7);
    const HARD = 30;
    const L0 = 100;
    const th = THEMES[p.theme] || THEMES.default;
    const po = orientForPreset(p);
    const parts = [];
    let mnX = Infinity, mxX = -Infinity, mnY = Infinity, mxY = -Infinity;
    function bb(x, y) { if (x<mnX) mnX=x; if (x>mxX) mxX=x; if (y<mnY) mnY=y; if (y>mxY) mxY=y; }
    function rec(p1, p2, depth, activeAtLeft) {
      if (depth > tierCap || depth > HARD) return;
      const dx=p2.x-p1.x, dy=p2.y-p1.y, len=Math.hypot(dx,dy);
      const ux=dx/len, uy=dy/len, px=uy, py=-ux;
      const h = len * ratio;
      const t1={x:p1.x+h*px, y:p1.y+h*py};
      const t2={x:p2.x+h*px, y:p2.y+h*py};
      bb(p1.x,p1.y); bb(p2.x,p2.y); bb(t1.x,t1.y); bb(t2.x,t2.y);
      let vx, vy, oX, oY;
      if (activeAtLeft) { vx=t1.x; vy=t1.y; oX=ux; oY=uy; }
      else              { vx=t2.x; vy=t2.y; oX=-ux; oY=-uy; }
      const ax = vx + len*cT*(cT*oX + sT*px);
      const ay = vy + len*cT*(cT*oY + sT*py);
      bb(ax, ay);
      const color = th.colors[Math.min(depth, th.colors.length-1)];
      parts.push([depth, `<polygon points="${p1.x},${p1.y} ${p2.x},${p2.y} ${t2.x},${t2.y} ${t1.x},${t1.y}" fill="${color}"/>`]);
      parts.push([depth, `<polygon points="${t1.x},${t1.y} ${t2.x},${t2.y} ${ax},${ay}" fill="${color}"/>`]);
      const apex = { x: ax, y: ay };
      if (activeAtLeft) {
        rec(t1, apex, depth+1, po[depth+1] ? po[depth+1].L : false);
        rec(apex, t2, depth+1, po[depth+1] ? po[depth+1].R : true);
      } else {
        rec(apex, t2, depth+1, po[depth+1] ? po[depth+1].L : false);
        rec(t1, apex, depth+1, po[depth+1] ? po[depth+1].R : true);
      }
    }
    rec({x:-L0/2,y:L0}, {x:L0/2,y:L0}, 0, p.rootL);
    parts.sort((a,b)=>a[0]-b[0]);
    const pad = 6;
    const w = (mxX-mnX) + 2*pad, hgt = (mxY-mnY) + 2*pad;
    return `<svg viewBox="${mnX-pad} ${mnY-pad} ${w} ${hgt}" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid meet">${parts.map(x=>x[1]).join('')}</svg>`;
  }

  const presetsEl = document.getElementById('presets');
  function buildPresetButtons() {
    presetsEl.innerHTML = '';
    PRESETS.forEach((p, i) => {
      const btn = document.createElement('button');
      btn.className = 'preset-btn';
      btn.dataset.i = i;
      btn.innerHTML = `<div class="preset-thumb">${buildPresetSvg(p)}</div><div class="preset-name">${p.name}</div>`;
      btn.addEventListener('click', () => applyPreset(i));
      presetsEl.appendChild(btn);
    });
  }
  function applyPreset(i) {
    const p = PRESETS[i];
    slider.value = p.theta;     valEl.textContent = p.theta;
    tslider.value = p.tiers;    tvalEl.textContent = p.tiers; tierLimit = p.tiers - 1;
    rslider.value = ratioToSlider(p.ratio); rvalEl.textContent = (1 / p.ratio).toFixed(2);
    gslider.value = gammaToSlider(p.gamma); gvalEl.textContent = p.gamma.toFixed(2);
    applyTheme(p.theme);
    rootActiveAtLeft = p.rootL;
    const po = orientForPreset(p);
    for (let d = 0; d <= ORIENT_MAX_DEPTH; d++) { orient[d].L = po[d].L; orient[d].R = po[d].R; }
    flipped.clear();
    presetsEl.querySelectorAll('.preset-btn').forEach((b, j) => b.classList.toggle('on', j === i));
    update();
  }
  buildPresetButtons();
  applyTheme('default');

  // orient[depth][side]: activeAtLeft for the child at `depth` whose parent
  // spawned it via its left-leg ('L') or right-leg ('R').
  // Defaults match "active angle closer to parent's right angle":
  //   L-leg child -> active at right (false), R-leg child -> active at left (true).
  // For depths beyond ORIENT_MAX_DEPTH the defaults are used implicitly.
  const orient = [];
  for (let d = 0; d <= ORIENT_MAX_DEPTH; d++) orient.push({L: false, R: true});
  const DEFAULT_ORIENT = {L: false, R: true};
  function orientAt(depth, side) {
    return (depth <= ORIENT_MAX_DEPTH ? orient[depth] : DEFAULT_ORIENT)[side];
  }

  let thetaRad = 0;
  let cT = 1, sT = 0;                 // cached cos/sin of thetaRad
  let items = [];                     // items[d] = [{sqPts, triPts, len}, ...]
  let colorMode = 'size';             // 'tier' | 'size'
  let triMode = 'match';              // 'black' | 'match'
  let limitMode = 'tier';             // 'tier' | 'size'
  let minSize = 4;
  let ratio = 1.0;                    // height/width of rectangles (1 = square)
  let rootActiveAtLeft = true;        // T1 (depth-0) triangle orientation
  const flipped = new Set();          // paths where the user clicked to mirror this subtree

  function computeDefaultActive(path, depth) {
    if (path === '') return rootActiveAtLeft;
    return orientAt(depth, path[path.length - 1]);
  }
  const SCALES = ['log', 'linear', 'sqrt', 'rank'];
  let scaleIdx = 0;
  let minX, maxX, minY, maxY;
  function bump(x, y) {
    if (x < minX) minX = x; if (x > maxX) maxX = x;
    if (y < minY) minY = y; if (y > maxY) maxY = y;
  }

  function maybeRecurse(p1, p2, depth, childLen, path, parentMirror) {
    if (depth > HARD_DEPTH_CAP) return;
    if (limitMode === 'tier' && depth > tierLimit) return;
    if (limitMode === 'size' && childLen < minSize) return;
    drawUnit(p1, p2, depth, path, parentMirror);
  }

  function drawUnit(p1, p2, depth, path, parentMirror) {
    const mirror = parentMirror !== flipped.has(path);   // XOR
    const def = computeDefaultActive(path, depth);
    const activeAtLeft = mirror ? !def : def;
    const dx = p2.x - p1.x, dy = p2.y - p1.y;
    const len = Math.hypot(dx, dy);
    const ux = dx / len, uy = dy / len;
    const px = uy, py = -ux;
    const h = len * ratio;
    const t1 = { x: p1.x + h * px, y: p1.y + h * py };
    const t2 = { x: p2.x + h * px, y: p2.y + h * py };

    bump(p1.x, p1.y); bump(p2.x, p2.y); bump(t1.x, t1.y); bump(t2.x, t2.y);

    let vx, vy, oDirX, oDirY;
    if (activeAtLeft) { vx = t1.x; vy = t1.y; oDirX = ux;  oDirY = uy;  }
    else              { vx = t2.x; vy = t2.y; oDirX = -ux; oDirY = -uy; }
    const apexX = vx + len * cT * (cT * oDirX + sT * px);
    const apexY = vy + len * cT * (cT * oDirY + sT * py);
    bump(apexX, apexY);

    (items[depth] ||= []).push({
      sqPts: `${p1.x},${p1.y} ${p2.x},${p2.y} ${t2.x},${t2.y} ${t1.x},${t1.y}`,
      triPts: `${t1.x},${t1.y} ${t2.x},${t2.y} ${apexX},${apexY}`,
      len: len,
      path: path,
    });

    const apex = { x: apexX, y: apexY };
    // L = active-side leg, R = non-active-side leg.
    if (activeAtLeft) {
      maybeRecurse(t1, apex, depth + 1, len * cT, path + 'L', mirror);
      maybeRecurse(apex, t2, depth + 1, len * sT, path + 'R', mirror);
    } else {
      maybeRecurse(apex, t2, depth + 1, len * cT, path + 'L', mirror);
      maybeRecurse(t1, apex, depth + 1, len * sT, path + 'R', mirror);
    }
  }

  function assignColors() {
    const N = theme.colors.length;
    if (colorMode !== 'size') return;
    const flat = [].concat(...items.filter(b => b));
    const scale = SCALES[scaleIdx];
    if (scale === 'rank') {
      const sorted = flat.slice().sort((a, b) => b.len - a.len);
      const denom = Math.max(sorted.length - 1, 1);
      sorted.forEach((it, i) => { it._idx = Math.round(i / denom * (N - 1)); });
      return;
    }
    const f = (scale === 'log')  ? Math.log
            : (scale === 'sqrt') ? Math.sqrt
            : (x => x);
    let hi = -Infinity, lo = Infinity;
    for (const it of flat) {
      if (it.len > hi) hi = it.len;
      if (it.len < lo) lo = it.len;
    }
    const fHi = f(hi), fLo = f(lo), denom = (fHi - fLo) || 1;
    const gamma = sliderToGamma(gslider.value);
    for (const it of flat) {
      const t = (fHi - f(it.len)) / denom;
      it._idx = Math.round(Math.pow(t, gamma) * (N - 1));
    }
  }

  function emitSvg() {
    const N = theme.colors.length;
    let out = "";
    for (let d = 0; d < items.length; d++) {
      const band = items[d];
      if (!band) continue;
      for (const it of band) {
        const idx = (colorMode === 'tier') ? d : it._idx;
        const color = theme.colors[Math.min(Math.max(idx, 0), N - 1)];
        const triFill = (triMode === 'match') ? color : theme.triFill;
        out += `<g data-path="${it.path}">`
             + `<polygon points="${it.sqPts}" fill="${color}"/>`
             + `<polygon points="${it.triPts}" fill="${triFill}"/>`
             + `</g>`;
      }
    }
    return out;
  }

  function updateThetaIcon(deg) {
    const tri = document.getElementById('thetaTri');
    const arc = document.getElementById('thetaArc');
    if (!tri || !arc) return;
    const bx = 3, by = 25, rx = 25;
    const L = rx - bx;
    const a = deg * Math.PI / 180;
    const ca = Math.cos(a), sa = Math.sin(a);
    const apexX = bx + L * ca * ca;
    const apexY = by - L * ca * sa;
    tri.setAttribute('d', `M ${bx} ${by} L ${rx} ${by} L ${apexX.toFixed(2)} ${apexY.toFixed(2)} Z`);
    const r = 5;
    const ex = bx + r * ca;
    const ey = by - r * sa;
    arc.setAttribute('d', `M ${bx + r} ${by} A ${r} ${r} 0 0 0 ${ex.toFixed(2)} ${ey.toFixed(2)}`);
  }

  // Slider: thin (left, thickness 0.1) -> square (mid, thickness 1.0) -> thick (right, thickness 3.0)
  // Internal ratio = 1 / thickness.
  function sliderToRatio(v) {
    v = +v;
    let t;
    if (v <= 50) t = 0.1 + (v / 50) * 0.9;       // 0..50  -> 0.1..1.0
    else         t = 1.0 + ((v - 50) / 50) * 2.0; // 50..100 -> 1.0..3.0
    return 1 / t;
  }
  function ratioToSlider(r) {
    const t = 1 / r;
    if (t <= 1.0) return Math.round((t - 0.1) / 0.9 * 50);
    return Math.round(50 + (t - 1.0) / 2.0 * 50);
  }
  function updateTiersIcon(n) {
    const g = document.getElementById('tiersIconG');
    if (!g) return;
    const cx = 14, bottom = 25, top = 3, totalH = bottom - top;
    let barH = Math.min(2.6, (totalH * 0.7) / n);
    let gap = (totalH - n * barH) / Math.max(n - 1, 1);
    if (gap < 0.35) { gap = 0.35; barH = (totalH - (n - 1) * gap) / n; }
    let parts = '', y = bottom;
    for (let i = 0; i < n; i++) {
      const w = Math.max(2, 22 * Math.pow(0.78, i));
      const x = cx - w / 2;
      y -= barH;
      parts += `<rect x="${x.toFixed(2)}" y="${y.toFixed(2)}" width="${w.toFixed(2)}" height="${barH.toFixed(2)}" fill="var(--accent)"/>`;
      y -= gap;
    }
    g.innerHTML = parts;
  }

  function applyLimitVisibility() {
    document.querySelectorAll('.srow[data-limit]').forEach(el => {
      el.classList.toggle('active', el.dataset.limit === limitMode);
    });
  }

  // Color-shift slider: 0..1000 maps logarithmically to γ in [0.2, 5.0].
  // Slider midpoint (500) corresponds to γ = 1.0.
  const GAMMA_MIN = 0.2, GAMMA_MAX = 5.0;
  const _LGmin = Math.log(GAMMA_MIN), _LGmax = Math.log(GAMMA_MAX);
  function sliderToGamma(v) {
    return Math.exp(_LGmin + (+v / 1000) * (_LGmax - _LGmin));
  }
  function gammaToSlider(g) {
    return Math.round((Math.log(g) - _LGmin) / (_LGmax - _LGmin) * 1000);
  }

  function updateGammaIcon(gamma) {
    const path = document.getElementById('gammaPath');
    if (!path) return;
    const steps = 24;
    let d = '';
    for (let i = 0; i <= steps; i++) {
      const tx = i / steps;
      const ty = Math.pow(tx, gamma);
      const x = 3 + tx * 22, y = 25 - ty * 22;
      d += (i === 0 ? 'M' : ' L') + x.toFixed(2) + ' ' + y.toFixed(2);
    }
    path.setAttribute('d', d);
  }

  function updateRatioIcon(r) {
    const rect = document.getElementById('ratioRect');
    if (!rect) return;
    const maxSize = 22, minSize = 6;
    let w, h;
    if (r >= 1) { h = maxSize; w = maxSize / r; }
    else        { w = maxSize; h = maxSize * r; }
    w = Math.max(w, minSize); h = Math.max(h, minSize);
    rect.setAttribute('x', 14 - w / 2);
    rect.setAttribute('y', 14 - h / 2);
    rect.setAttribute('width', w);
    rect.setAttribute('height', h);
  }

  function update() {
    const deg = +slider.value;
    valEl.textContent = deg;
    updateThetaIcon(deg);
    updateTiersIcon(+tslider.value);
    updateGammaIcon(sliderToGamma(gslider.value));
    thetaRad = deg * Math.PI / 180;
    cT = Math.cos(thetaRad); sT = Math.sin(thetaRad);
    minSize = +mslider.value;
    ratio   = sliderToRatio(rslider.value);
    rvalEl.textContent = (1 / ratio).toFixed(2);
    updateRatioIcon(ratio);

    items = [];
    minX = Infinity; maxX = -Infinity; minY = Infinity; maxY = -Infinity;
    const BL = { x: -L / 2, y: L };
    const BR = { x:  L / 2, y: L };
    drawUnit(BL, BR, 0, '', false);

    assignColors();
    contentG.innerHTML = emitSvg();

    const pad = 10;
    svg.setAttribute('viewBox',
      `${minX - pad} ${minY - pad} ${(maxX - minX) + 2 * pad} ${(maxY - minY) + 2 * pad}`);
  }
  document.getElementById('rand').addEventListener('click', () => {
    rootActiveAtLeft = Math.random() < 0.5;
    for (let d = 1; d <= ORIENT_MAX_DEPTH; d++) {
      orient[d].L = Math.random() < 0.5;
      orient[d].R = Math.random() < 0.5;
    }
    flipped.clear();
    update();
  });

  contentG.addEventListener('click', (e) => {
    const g = e.target.closest('g');
    if (!g) return;
    const path = g.dataset.path;
    if (path === undefined) return;
    if (flipped.has(path)) flipped.delete(path);
    else flipped.add(path);
    update();
  });

  // Export
  const exportBtn = document.getElementById('export');
  const exportPicker = document.getElementById('exportPicker');
  exportBtn.addEventListener('click', () => {
    exportBtn.style.display = 'none';
    exportPicker.style.display = 'inline-flex';
  });
  exportPicker.addEventListener('click', (e) => {
    const aspect = e.target?.dataset?.aspect;
    if (!aspect) return;
    exportPicker.style.display = 'none';
    exportBtn.style.display = '';
    if (aspect === 'cancel') return;
    doExport(aspect);
  });

  function doExport(aspect) {
    const [aW, aH] = aspect === '16:9' ? [16, 9] : [9, 16];
    const scale = 200;                 // px per aspect unit -> 3200x1800 / 1800x3200
    const outW = aW * scale;
    const outH = aH * scale;
    const treeW = Math.max(maxX - minX, 1);
    const treeH = Math.max(maxY - minY, 1);
    const margin = 0.9;
    const k = Math.min(outW * margin / treeW, outH * margin / treeH);
    const offsetX = (outW - treeW * k) / 2 - minX * k;
    const offsetY = (outH - treeH * k) / 2 - minY * k;

    let svgOut = `<svg xmlns="http://www.w3.org/2000/svg" width="${outW}" height="${outH}" viewBox="0 0 ${outW} ${outH}">`;
    svgOut += `<rect width="${outW}" height="${outH}" fill="${theme.bg}"/>`;
    svgOut += `<g transform="translate(${offsetX} ${offsetY}) scale(${k})">`;
    svgOut += contentG.innerHTML;
    svgOut += `</g></svg>`;

    const blob = new Blob([svgOut], { type: 'image/svg+xml;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const img = new Image();
    img.onload = () => {
      const canvas = document.createElement('canvas');
      canvas.width = outW; canvas.height = outH;
      const ctx = canvas.getContext('2d');
      ctx.drawImage(img, 0, 0);
      URL.revokeObjectURL(url);
      canvas.toBlob((pngBlob) => {
        const link = document.createElement('a');
        link.download = `pythagorean-tree-${aspect.replace(':', 'x')}.png`;
        link.href = URL.createObjectURL(pngBlob);
        link.click();
        setTimeout(() => URL.revokeObjectURL(link.href), 1000);
      }, 'image/png');
    };
    img.onerror = () => {
      URL.revokeObjectURL(url);
      alert('Export failed — could not render SVG to image.');
    };
    img.src = url;
  }

  function limitLabel() {
    return limitMode === 'tier' ? 'tier count' : 'min size';
  }
  document.getElementById('limit').addEventListener('click', (e) => {
    limitMode = (limitMode === 'tier') ? 'size' : 'tier';
    e.currentTarget.textContent = limitLabel();
    applyLimitVisibility();
    update();
  });
  applyLimitVisibility();

  document.getElementById('tri').addEventListener('click', (e) => {
    triMode = (triMode === 'black') ? 'match' : 'black';
    e.currentTarget.textContent = triMode;
    update();
  });

  tslider.addEventListener('input', () => {
    const n = +tslider.value;
    tvalEl.textContent = n;
    tierLimit = n - 1;
    update();
  });

  gslider.addEventListener('input', () => {
    const g = sliderToGamma(gslider.value);
    gvalEl.textContent = g.toFixed(2);
    updateGammaIcon(g);
    update();
  });

  mslider.addEventListener('input', () => {
    mvalEl.textContent = mslider.value;
    if (limitMode === 'size') update();
  });

  rslider.addEventListener('input', update);

  slider.addEventListener('input', update);

  // Initial randomization of orientations
  rootActiveAtLeft = Math.random() < 0.5;
  for (let d = 1; d <= ORIENT_MAX_DEPTH; d++) {
    orient[d].L = Math.random() < 0.5;
    orient[d].R = Math.random() < 0.5;
  }

  update();
</script>
"""

for k, v in {"__W__": W, "__H__": H}.items():
    html = html.replace(k, str(v))

components.html(html, height=H + 250)
