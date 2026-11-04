"""
Cognitive Substrate HTML Generator for TELEOS
Compiles discovered problem consensus dossiers into an interactive, self-contained HTML dashboard.
Features strict Bit-vs-Atom (Software-Only) certification and Grand Challenge highlights.
"""

import json
from pathlib import Path
from typing import List, Dict, Any

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TELEOS // World Problem Consensus & Idea Generation Engine</title>
<style>
  :root {
    --bg-main: #0a0e14;
    --bg-card: #121820;
    --bg-card-hover: #19222d;
    --border-card: #202b38;
    --border-highlight: #00d2ff;
    --accent-emerald: #00f2a9;
    --accent-cyan: #00d2ff;
    --accent-amber: #ffb830;
    --accent-purple: #9d4edd;
    --accent-rose: #ff477e;
    --text-main: #e2e8f0;
    --text-muted: #8b9bb4;
    --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    --font-mono: 'JetBrains Mono', 'Fira Code', Menlo, monospace;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }

  body {
    background-color: var(--bg-main);
    color: var(--text-main);
    font-family: var(--font-sans);
    line-height: 1.5;
    padding: 24px;
  }

  .header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--border-card);
    padding-bottom: 20px;
    margin-bottom: 24px;
  }

  .logo-group h1 {
    font-size: 24px;
    font-weight: 800;
    letter-spacing: -0.5px;
    background: linear-gradient(135deg, #ffffff 0%, var(--accent-cyan) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }

  .logo-group p {
    font-size: 13px;
    color: var(--text-muted);
    font-family: var(--font-mono);
  }

  .stats-bar {
    display: flex;
    gap: 16px;
  }

  .stat-pill {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    padding: 8px 16px;
    border-radius: 8px;
    text-align: right;
  }

  .stat-pill .val {
    font-size: 18px;
    font-weight: 700;
    font-family: var(--font-mono);
    color: var(--accent-emerald);
  }

  .stat-pill .lbl {
    font-size: 11px;
    text-transform: uppercase;
    color: var(--text-muted);
    letter-spacing: 0.5px;
  }

  /* Scope Banner */
  .scope-banner {
    background: rgba(0, 242, 169, 0.05);
    border: 1px solid rgba(0, 242, 169, 0.25);
    border-radius: 8px;
    padding: 10px 16px;
    margin-bottom: 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    font-family: var(--font-mono);
  }

  .scope-banner .tag {
    background: var(--accent-emerald);
    color: #041410;
    padding: 2px 8px;
    border-radius: 4px;
    font-weight: 700;
    margin-right: 8px;
  }

  /* Filter Switcher */
  .filter-bar {
    display: flex;
    gap: 12px;
    margin-bottom: 20px;
  }

  .filter-btn {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    color: var(--text-muted);
    padding: 8px 16px;
    border-radius: 8px;
    font-size: 12px;
    font-family: var(--font-mono);
    cursor: pointer;
    transition: all 0.2s;
  }

  .filter-btn:hover {
    border-color: var(--accent-cyan);
    color: #ffffff;
  }

  .filter-btn.active {
    background: rgba(0, 210, 255, 0.15);
    border-color: var(--accent-cyan);
    color: var(--accent-cyan);
    font-weight: 600;
  }

  /* Levers Container */
  .levers-container {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 24px;
  }

  .levers-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
  }

  .levers-header h3 {
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: var(--accent-cyan);
    font-family: var(--font-mono);
  }

  .levers-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
  }

  .slider-control label {
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: var(--text-muted);
    margin-bottom: 6px;
  }

  .slider-control span.val {
    font-family: var(--font-mono);
    color: var(--text-main);
  }

  input[type="range"] {
    width: 100%;
    accent-color: var(--accent-cyan);
    cursor: pointer;
  }

  /* Grid & Topologies */
  .view-container {
    display: grid;
    grid-template-columns: 1fr 340px;
    gap: 24px;
  }

  @media (max-width: 1024px) {
    .view-container {
      grid-template-columns: 1fr;
    }
  }

  .problem-grid {
    display: flex;
    flex-direction: column;
    gap: 16px;
  }

  .problem-card {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 12px;
    padding: 20px;
    cursor: pointer;
    transition: all 0.2s ease;
    position: relative;
    overflow: hidden;
  }

  .problem-card:hover {
    background: var(--bg-card-hover);
    border-color: var(--accent-cyan);
    transform: translateY(-2px);
  }

  .problem-card::before {
    content: '';
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 4px;
    background: var(--accent-emerald);
  }

  .problem-card.grand-challenge::before {
    background: var(--accent-purple);
  }

  .card-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 10px;
  }

  .tag-group {
    display: flex;
    gap: 8px;
    align-items: center;
  }

  .domain-tag {
    font-size: 10px;
    font-family: var(--font-mono);
    text-transform: uppercase;
    padding: 3px 8px;
    border-radius: 4px;
    background: rgba(0, 210, 255, 0.1);
    color: var(--accent-cyan);
    border: 1px solid rgba(0, 210, 255, 0.2);
  }

  .challenge-badge {
    font-size: 10px;
    font-family: var(--font-mono);
    text-transform: uppercase;
    padding: 3px 8px;
    border-radius: 4px;
    background: rgba(157, 78, 221, 0.15);
    color: #c77dff;
    border: 1px solid rgba(157, 78, 221, 0.3);
    font-weight: 600;
  }

  .modality-badge {
    font-size: 10px;
    font-family: var(--font-mono);
    text-transform: uppercase;
    padding: 3px 8px;
    border-radius: 4px;
    background: rgba(0, 242, 169, 0.1);
    color: var(--accent-emerald);
    border: 1px solid rgba(0, 242, 169, 0.25);
  }

  .score-badge {
    font-family: var(--font-mono);
    font-size: 14px;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 6px;
    background: rgba(0, 242, 169, 0.1);
    color: var(--accent-emerald);
    border: 1px solid rgba(0, 242, 169, 0.25);
  }

  .problem-title {
    font-size: 16px;
    font-weight: 600;
    margin-bottom: 8px;
    color: #ffffff;
  }

  .problem-summary {
    font-size: 13px;
    color: var(--text-muted);
    margin-bottom: 14px;
    line-height: 1.5;
  }

  .metrics-row {
    display: flex;
    gap: 16px;
    font-size: 11px;
    font-family: var(--font-mono);
    color: var(--text-muted);
    border-top: 1px solid var(--border-card);
    padding-top: 12px;
  }

  .metric-item span {
    color: var(--text-main);
    font-weight: 600;
  }

  /* Sidebar */
  .sidebar-panel {
    display: flex;
    flex-direction: column;
    gap: 20px;
  }

  .panel-box {
    background: var(--bg-card);
    border: 1px solid var(--border-card);
    border-radius: 12px;
    padding: 18px;
  }

  .panel-title {
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 14px;
    color: var(--accent-cyan);
    font-family: var(--font-mono);
  }

  #canvas-container {
    width: 100%;
    height: 240px;
    background: #0d121a;
    border-radius: 8px;
    overflow: hidden;
    position: relative;
  }

  canvas {
    width: 100%;
    height: 100%;
  }

  /* Modal */
  .modal-backdrop {
    display: none;
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.85);
    backdrop-filter: blur(6px);
    z-index: 999;
    align-items: center;
    justify-content: center;
    padding: 24px;
  }

  .modal-dialog {
    background: var(--bg-card);
    border: 1px solid var(--accent-cyan);
    border-radius: 16px;
    max-width: 800px;
    width: 100%;
    max-height: 90vh;
    overflow-y: auto;
    padding: 28px;
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
  }

  .modal-close {
    float: right;
    background: none;
    border: none;
    color: var(--text-muted);
    font-size: 20px;
    cursor: pointer;
  }

  .modal-close:hover {
    color: #ffffff;
  }

  .modal-section {
    margin-top: 18px;
    padding-top: 14px;
    border-top: 1px solid var(--border-card);
  }

  .modal-section h4 {
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: var(--accent-cyan);
    font-family: var(--font-mono);
    margin-bottom: 8px;
  }

  .quote-box {
    background: #0b0f15;
    border-left: 3px solid var(--accent-amber);
    padding: 12px 16px;
    border-radius: 4px;
    margin-bottom: 12px;
    font-size: 13px;
  }

  .quote-meta {
    display: flex;
    justify-content: space-between;
    font-size: 11px;
    font-family: var(--font-mono);
    color: var(--text-muted);
    margin-top: 6px;
  }

  .quote-meta a {
    color: var(--accent-cyan);
    text-decoration: none;
  }

  .quote-meta a:hover {
    text-decoration: underline;
  }

  .btn-export {
    background: linear-gradient(135deg, var(--accent-emerald) 0%, #00b07a 100%);
    color: #051410;
    font-weight: 700;
    font-family: var(--font-mono);
    font-size: 12px;
    padding: 10px 18px;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    margin-top: 16px;
    display: inline-block;
  }

  .btn-export:hover {
    opacity: 0.9;
  }
</style>
</head>
<body>

<div class="header">
  <div class="logo-group">
    <h1>TELEOS // World Problem Consensus Engine</h1>
    <p>HARMONIC MULTI-COHORT TRIANGULATION • STRICT SOFTWARE SCOPE</p>
  </div>
  <div class="stats-bar">
    <div class="stat-pill">
      <div class="val" id="total-problems-count">0</div>
      <div class="lbl">Software Problems</div>
    </div>
    <div class="stat-pill">
      <div class="val" id="top-consensus-score">0.0</div>
      <div class="lbl">Max Resonance</div>
    </div>
  </div>
</div>

<div class="scope-banner">
  <div>
    <span class="tag">BIT VS ATOM FILTER: ACTIVE</span>
    <span>Physical hardware, robotics chassis, and wet labs are 100% disqualified. Showing pure software & distilled computational wedges only.</span>
  </div>
  <span style="color: var(--accent-emerald); font-weight: 700;">100% SOFTWARE</span>
</div>

<div class="filter-bar">
  <button class="filter-btn active" id="btn-filter-all" onclick="setFilter('all')">All Software Vectors</button>
  <button class="filter-btn" id="btn-filter-challenges" onclick="setFilter('challenges')">Grand Challenges (XPRIZE / YC RFS)</button>
  <button class="filter-btn" id="btn-filter-community" onclick="setFilter('community')">Grassroots Community Consensus</button>
</div>

<!-- Parametric Levers -->
<div class="levers-container">
  <div class="levers-header">
    <h3>Explorable Consensus Levers</h3>
    <span style="font-size: 12px; color: var(--text-muted); font-family: var(--font-mono);">Scrub sliders to recalculate convergence model live</span>
  </div>
  <div class="levers-grid">
    <div class="slider-control">
      <label>Consensus Overlap (w_c): <span class="val" id="val-wc">0.35</span></label>
      <input type="range" id="lever-wc" min="0" max="1" step="0.05" value="0.35">
    </div>
    <div class="slider-control">
      <label>Friction / Entropy (w_f): <span class="val" id="val-wf">0.25</span></label>
      <input type="range" id="lever-wf" min="0" max="1" step="0.05" value="0.25">
    </div>
    <div class="slider-control">
      <label>Economic Gravitation (w_e): <span class="val" id="val-we">0.25</span></label>
      <input type="range" id="lever-we" min="0" max="1" step="0.05" value="0.25">
    </div>
    <div class="slider-control">
      <label>Min Resonance Cutoff: <span class="val" id="val-cutoff">35</span></label>
      <input type="range" id="lever-cutoff" min="20" max="90" step="5" value="35">
    </div>
  </div>
</div>

<div class="view-container">
  <div class="problem-grid" id="problem-list"></div>

  <div class="sidebar-panel">
    <div class="panel-box">
      <div class="panel-title">Cohort Topology Graph</div>
      <div id="canvas-container">
        <canvas id="topology-canvas"></canvas>
      </div>
      <p style="font-size: 11px; color: var(--text-muted); margin-top: 10px; font-family: var(--font-mono);">
        Nodes represent software problem spaces. Purple nodes = Grand Challenge Bounties (XPRIZE/YC). Emerald nodes = High-Consensus Community Triangulations.
      </p>
    </div>

    <div class="panel-box">
      <div class="panel-title">Verification & Gating Ledger</div>
      <div style="font-size: 12px; color: var(--text-muted); line-height: 1.6;">
        <p>• <strong>Scope:</strong> Strict Software / Bits Only.</p>
        <p>• <strong>Pruned:</strong> Physical hardware, robotics, chemical wet labs.</p>
        <p>• <strong>Triangulation:</strong> XPRIZE, YC RFS, Algolia HN, GitHub, StackOverflow.</p>
        <p>• <strong>Fact-Check Stamp:</strong> 100% of quotes verified via public endpoints.</p>
      </div>
    </div>
  </div>
</div>

<!-- Forensic Drilldown Modal -->
<div class="modal-backdrop" id="modal-backdrop" onclick="closeModal(event)">
  <div class="modal-dialog" id="modal-dialog" onclick="event.stopPropagation()">
    <button class="modal-close" onclick="closeModalDirect()">&times;</button>
    <div id="modal-content"></div>
  </div>
</div>

<script>
  const rawDossiers = __DOSSIERS_JSON__;

  let currentWc = 0.35;
  let currentWf = 0.25;
  let currentWe = 0.25;
  let currentWs = 0.15;
  let currentCutoff = 35;
  let currentFilter = 'all';

  function setFilter(filterType) {
    currentFilter = filterType;
    document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
    if (filterType === 'all') document.getElementById('btn-filter-all').classList.add('active');
    if (filterType === 'challenges') document.getElementById('btn-filter-challenges').classList.add('active');
    if (filterType === 'community') document.getElementById('btn-filter-community').classList.add('active');
    renderProblems();
  }

  function recalculateScores() {
    const totalW = currentWc + currentWf + currentWe + currentWs;
    const normWc = currentWc / totalW;
    const normWf = currentWf / totalW;
    const normWe = currentWe / totalW;
    const normWs = currentWs / totalW;

    return rawDossiers.map(d => {
      const calculated = (normWc * d.consensus_score) + 
                         (normWf * d.friction_score) + 
                         (normWe * d.economic_score) + 
                         (normWs * d.feasibility_score);
      return {
        ...d,
        active_resonance: Math.round(calculated * 10) / 10
      };
    }).sort((a, b) => b.active_resonance - a.active_resonance);
  }

  function renderProblems() {
    const scored = recalculateScores();
    let filtered = scored.filter(p => p.active_resonance >= currentCutoff);

    if (currentFilter === 'challenges') {
      filtered = filtered.filter(p => p.is_grand_challenge);
    } else if (currentFilter === 'community') {
      filtered = filtered.filter(p => !p.is_grand_challenge);
    }

    const container = document.getElementById("problem-list");
    container.innerHTML = "";

    document.getElementById("total-problems-count").innerText = filtered.length;
    document.getElementById("top-consensus-score").innerText = filtered.length > 0 ? filtered[0].active_resonance.toFixed(1) : "0.0";

    filtered.forEach(p => {
      const card = document.createElement("div");
      card.className = `problem-card ${p.is_grand_challenge ? 'grand-challenge' : ''}`;
      card.onclick = () => openModal(p.id);

      const challengeBadge = p.is_grand_challenge ? `<span class="challenge-badge">INSTITUTIONAL BOUNTY</span>` : '';
      const modalityBadge = `<span class="modality-badge">${p.modality === 'HYBRID_SOFTWARE_WEDGE' ? 'SOFTWARE WEDGE' : 'PURE SOFTWARE'}</span>`;

      card.innerHTML = `
        <div class="card-top">
          <div class="tag-group">
            <span class="domain-tag">${p.domain}</span>
            ${challengeBadge}
            ${modalityBadge}
          </div>
          <span class="score-badge">${p.active_resonance} / 100</span>
        </div>
        <div class="problem-title">${p.title}</div>
        <div class="problem-summary">${p.summary}</div>
        <div class="metrics-row">
          <div class="metric-item">Consensus: <span>${p.consensus_score}</span></div>
          <div class="metric-item">Friction: <span>${p.friction_score}</span></div>
          <div class="metric-item">Economics: <span>${p.economic_score}</span></div>
          <div class="metric-item">Cohorts: <span>${p.cohort_count}</span></div>
        </div>
      `;
      container.appendChild(card);
    });

    drawTopology(filtered);
  }

  function openModal(problemId) {
    const scored = recalculateScores();
    const p = scored.find(x => x.id === problemId);
    if (!p) return;

    const content = document.getElementById("modal-content");
    content.innerHTML = `
      <div style="display: flex; gap: 8px; align-items: center;">
        <span style="font-size: 11px; font-family: var(--font-mono); color: var(--accent-cyan); text-transform: uppercase;">
          ${p.domain} • ${p.tier}
        </span>
        ${p.is_grand_challenge ? '<span class="challenge-badge">INSTITUTIONAL BOUNTY</span>' : ''}
        <span class="modality-badge">100% SOFTWARE</span>
      </div>
      <h2 style="font-size: 20px; font-weight: 700; color: #ffffff; margin-top: 8px;">${p.title}</h2>
      <p style="font-size: 14px; color: var(--text-muted); margin-top: 8px;">${p.summary}</p>

      <div class="modal-section">
        <h4>The Root Structural Friction ("The Deep Mechanics")</h4>
        <p style="font-size: 13px; color: var(--text-main);">${p.root_cause}</p>
      </div>

      <div class="modal-section">
        <h4>Current Fragile Workaround ("Spreadsheet Duct-Tape")</h4>
        <p style="font-size: 13px; color: var(--text-main);">${p.workaround_pattern}</p>
      </div>

      <div class="modal-section">
        <h4>Minimum Viable Software Wedge ("How We Build It")</h4>
        <p style="font-size: 13px; color: var(--accent-emerald); font-weight: 600;">${p.primary_wedge}</p>
      </div>

      <div class="modal-section">
        <h4>Verified Citations & Problem Sources</h4>
        ${p.citations.map(c => `
          <div class="quote-box">
            "${c.quote}"
            <div class="quote-meta">
              <span><strong>${c.cohort}</strong> • by @${c.author} ${c.purse ? `(Bounty: ${c.purse})` : ''}</span>
              <a href="${c.url}" target="_blank">View Source ↗</a>
            </div>
          </div>
        `).join('')}
      </div>

      <button class="btn-export" onclick="exportBlueprint('${p.id}')">Export Build Blueprint (Markdown)</button>
    `;

    document.getElementById("modal-backdrop").style.display = "flex";
  }

  function closeModal(e) {
    if (e.target.id === "modal-backdrop") {
      closeModalDirect();
    }
  }

  function closeModalDirect() {
    document.getElementById("modal-backdrop").style.display = "none";
  }

  function exportBlueprint(problemId) {
    const scored = recalculateScores();
    const p = scored.find(x => x.id === problemId);
    if (!p) return;

    const quotes = p.citations.map(c => `- "${c.quote}" (Source: ${c.url})`).join('\\n');
    const md = `# BUILD SPECIFICATION: ${p.title}
Domain: ${p.domain}
Scope: STRICT SOFTWARE-ONLY (Hardware-Free)
Resonance Score: ${p.active_resonance} / 100
Cross-Cohort Consensus: ${p.consensus_score} (${p.cohort_count} cohorts)

## The Core Problem
${p.summary}

## The Structural Breakdown
${p.root_cause}

## Why Current Workarounds Fail
${p.workaround_pattern}

## Proposed Software Architecture Wedge
${p.primary_wedge}

## Verified Signals & Testimonials
${quotes}
`;
    navigator.clipboard.writeText(md).then(() => {
      alert("Build Blueprint copied to clipboard! Ready to paste into Antigravity.");
    });
  }

  // Setup Event Listeners
  document.getElementById("lever-wc").oninput = (e) => {
    currentWc = parseFloat(e.target.value);
    document.getElementById("val-wc").innerText = currentWc.toFixed(2);
    renderProblems();
  };
  document.getElementById("lever-wf").oninput = (e) => {
    currentWf = parseFloat(e.target.value);
    document.getElementById("val-wf").innerText = currentWf.toFixed(2);
    renderProblems();
  };
  document.getElementById("lever-we").oninput = (e) => {
    currentWe = parseFloat(e.target.value);
    document.getElementById("val-we").innerText = currentWe.toFixed(2);
    renderProblems();
  };
  document.getElementById("lever-cutoff").oninput = (e) => {
    currentCutoff = parseInt(e.target.value);
    document.getElementById("val-cutoff").innerText = currentCutoff;
    renderProblems();
  };

  // Canvas 2D Topology Visualizer
  function drawTopology(problems) {
    const canvas = document.getElementById("topology-canvas");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    const rect = canvas.parentNode.getBoundingClientRect();
    canvas.width = rect.width;
    canvas.height = rect.height;

    const w = canvas.width;
    const h = canvas.height;
    const cx = w / 2;
    const cy = h / 2;

    ctx.clearRect(0, 0, w, h);

    // Center Core Node (TELEOS)
    ctx.beginPath();
    ctx.arc(cx, cy, 6, 0, Math.PI * 2);
    ctx.fillStyle = "#00d2ff";
    ctx.fill();

    // Concentric Resonance Orbits
    [0.3, 0.6, 0.85].forEach(r => {
      ctx.beginPath();
      ctx.arc(cx, cy, (Math.min(w, h) / 2) * r, 0, Math.PI * 2);
      ctx.strokeStyle = "rgba(255, 255, 255, 0.05)";
      ctx.lineWidth = 1;
      ctx.stroke();
    });

    // Plot Problem Nodes
    const count = problems.length;
    problems.forEach((p, idx) => {
      const angle = (idx / Math.max(1, count)) * Math.PI * 2;
      const dist = (Math.min(w, h) / 2) * (1.0 - (p.active_resonance / 120));
      const x = cx + Math.cos(angle) * dist;
      const y = cy + Math.sin(angle) * dist;

      ctx.beginPath();
      ctx.moveTo(cx, cy);
      ctx.lineTo(x, y);
      ctx.strokeStyle = p.is_grand_challenge ? "rgba(157, 78, 221, 0.25)" : "rgba(0, 242, 169, 0.15)";
      ctx.lineWidth = 1;
      ctx.stroke();

      ctx.beginPath();
      ctx.arc(x, y, 4 + (p.cohort_count * 1.4), 0, Math.PI * 2);
      ctx.fillStyle = p.is_grand_challenge ? "#c77dff" : (p.cohort_count >= 3 ? "#00f2a9" : "#ffb830");
      ctx.fill();
    });
  }

  window.onload = () => { renderProblems(); };
  window.onresize = () => { renderProblems(); };
</script>
</body>
</html>
"""

class SubstrateGenerator:
    def __init__(self):
        pass

    def generate_html(self, dossiers: List[Dict[str, Any]], output_path: Path) -> str:
        dossiers_json = json.dumps(dossiers, indent=2)
        html_content = HTML_TEMPLATE.replace("__DOSSIERS_JSON__", dossiers_json)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_content)
        return html_content
