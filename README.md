# Teleos Consensus Engine (`teleos-consensus-engine`)

> **"One seismograph shaking is a garbage truck passing by. Three seismographs across distinct fault lines registering the same tremor is an earthquake."**

**Human–AI Collaborative Engineering Build**  
- **Root-Cause Diagnostic Heuristics & Cross-Cohort Consensus Rules**: Robert Zerby ([@Zerbytheboss](https://x.com/Zerbytheboss) | [Hindsight Wise](https://github.com/HindsightWise))  
- **TF-IDF Bigram Graph Clustering, Probes & Interactive Substrate**: AI Collaborator (Claude / Gemini)

---

## Overview

Single-source feedback signals (a lone GitHub issue or an isolated forum complaint) frequently mislead engineering teams into building brittle point fixes. **Teleos Consensus Engine** is an autonomous multi-probe signal ingestion and graph-clustering pipeline that listens across disparate world signals (Hacker News, GitHub Issues, StackOverflow, grand challenges, specialized forums, and web search) and requires **cross-cohort consensus** before promoting an operational pain point into an actionable engineering blueprint.

---

## Quickstart

Inspect all CLI subcommands:
```bash
python3 teleos.py --help
```

### 1. Run a Multi-Cohort Consensus Scan
Scan all domains or a specific domain (`devtools`, `ai-workflows`, `small-business-ops`, `data-ops`):
```bash
# Scan all domains
python3 teleos.py scan --domain all --limit 15

# Scan a targeted domain
python3 teleos.py scan --domain ai-workflows
```

### 2. View Top Discovered Problems
```bash
python3 teleos.py list --limit 15
```

### 3. Deep-Dive Forensic Dossier
Inspect the root cause, fragile workarounds, proposed software wedge, and verbatim citations for any problem:
```bash
python3 teleos.py show cluster_1_ai-workflows
```

### 4. Scaffold a Starter Solution Project
Generate a concrete runnable starter project (`README.md`, `solution.py`, `test_solution.py`) from a discovered problem cluster:
```bash
python3 teleos.py scaffold cluster_1_ai-workflows
```

### 5. Launch the Interactive Cognitive Substrate
Open the interactive dashboard in your browser with real-time parametric levers:
```bash
open teleos_substrate.html
```

---

## Architecture & Triangulation

1. **Multi-Cohort Signal Probes (`probes/`)**:
   - `github_probe.py`: Harvests high-friction issue and PR telemetry across target open-source repositories.
   - `hn_probe.py`: Extracts practitioner failure reports and operational bottlenecks from Hacker News threads (HN Algolia).
   - `so_probe.py`: Collects chronic workflow pain from StackExchange developer questions.
   - `web_probe.py`: Collects structured pain signals across developer and operator cohorts.
   - `grand_challenge_probe.py`: Tracks active open institutional grand challenges with temporal submission gating.
2. **Text Processing & Graph Consensus Clustering (`engine/`)**:
   - `engine/text_processor.py`: Tokenization, bigram extraction, lexical entropy, workaround severity, and economic gravitation detection.
   - `engine/clusterer.py`: L2-normalized TF-IDF bigram vectors and topic-ontology adjacency graph linking signals across distinct cohorts.
   - `engine/scorer.py`: Composite Problem Resonance Score ($R_i = w_c C_i + w_f F_i + w_e E_i + w_s S_i$) with software-scope and temporal gates.
3. **Blueprint Synthesizer, Scaffolder & Cockpit (`engine/`)**:
   - `engine/synthesizer.py`: Synthesizes root-cause diagnoses, workaround duct-tape patterns, execution modalities, and minimum viable software wedges.
   - `engine/scaffolder.py`: Scaffolds concrete runnable starter projects (`README.md`, `solution.py`, `test_solution.py`) under `~/.gemini/antigravity/scratch/`.
   - `engine/cockpit.py` & `engine/server.py`: Zero-dependency ANSI terminal cockpit and local API server.
4. **Interactive Cognitive Substrate & Persistence (`dashboard/`, `storage/`)**:
   - `dashboard/generator.py` & `teleos_substrate.html`: Compiles standalone, zero-dependency HTML Cognitive Substrates for visual evidence auditing.
   - `storage/db.py`: SQLite local persistence layer.

---

## Verification & Testing

Run the automated test suite covering multi-cohort clustering, software feasibility gating, temporal submission gating, and end-to-end pipeline execution:
```bash
pytest
# or with stdlib unittest:
python3 -m unittest discover -s tests -v
```
