<<<<<<< HEAD
# Teleos Consensus Engine (`teleos-consensus-engine`)

**Human–AI Collaborative Engineering Build**  
- **Root-Cause Diagnostic Heuristics & Cross-Cohort Consensus Rules**: Robert Zerby ([@Zerbytheboss](https://x.com/Zerbytheboss) | [Hindsight Wise](https://github.com/HindsightWise))  
- **TF-IDF Bigram Graph Clustering, Probes & Interactive Substrate**: AI Collaborator (Claude / Gemini)

---

## Overview

Single-source feedback signals (a lone GitHub issue or an isolated forum complaint) frequently mislead engineering teams into building brittle point fixes. **Teleos Consensus Engine** is a multi-probe signal ingestion and graph-clustering pipeline that requires **cross-cohort consensus** before promoting an operational pain point into an actionable engineering blueprint.

## Architecture

1. **Multi-Cohort Signal Probes (`probes/`)**:
   - `github_probe.py`: Harvests high-friction issue and PR telemetry across target open-source repositories.
   - `hn_probe.py`: Extracts practitioner failure reports and operational bottlenecks from Hacker News threads.
   - `web_probe.py`: Collects structured pain signals across developer and operator cohorts.
2. **TF-IDF Bigram & Graph Consensus Clusterer (`engine/clusterer.py` & `text_processor.py`)**:
   - Tokenizes signals, extracts bigrams, builds L2-normalized TF-IDF vectors, and constructs an adjacency graph linking signals across distinct cohorts.
3. **Blueprint Synthesizer & Scaffolder (`engine/synthesizer.py` & `scaffolder.py`)**:
   - Synthesizes root-cause diagnoses, execution modalities, and verification harnesses from verified multi-cohort clusters.
4. **Interactive Cognitive Substrate (`teleos_substrate.html` & `dashboard/`)**:
   - Standalone visual inspection interface for auditing cross-cohort signal clusters and root-cause evidence.

## Quick Start

```bash
python3 main.py --help
```
=======
# TELEOS // World Problem Consensus & Idea Generation Engine

> **"One seismograph shaking is a garbage truck passing by. Three seismographs across distinct fault lines registering the same tremor is an earthquake."**

TELEOS is an autonomous problem discovery engine that listens across disparate world signals (Hacker News, GitHub Issues, StackOverflow, specialized forums, and web search) to identify where people are suffering chronic operational friction, wasting time, and duct-taping broken workflows with spreadsheets and brittle scripts.

---

## Quickstart

### 1. Run a Multi-Cohort Consensus Scan
Scan all domains or a specific domain (`devtools`, `ai-workflows`, `small-business-ops`, `data-ops`):
```bash
# Scan all domains
python teleos.py scan --domain all --limit 15

# Scan a targeted domain
python teleos.py scan --domain ai-workflows
```

### 2. View Top Discovered Problems
```bash
python teleos.py list --limit 15
```

### 3. Deep-Dive Forensic Dossier
Inspect the root cause, fragile workarounds, proposed software wedge, and verbatim citations for any problem:
```bash
python teleos.py show cluster_1_ai-workflows
```

### 4. Export Ready-to-Code Build Blueprint
Generate an actionable engineering specification ready to build in Antigravity:
```bash
python teleos.py blueprint cluster_1_ai-workflows
```

### 5. Launch the Interactive Cognitive Substrate
Open the interactive dashboard in your browser with real-time Bret Victor parametric levers:
```bash
open teleos_substrate.html
```

---

## Architecture & Triangulation
- **`probes/`**: Sensory probes connecting to unauthenticated public APIs (HN Algolia, GitHub search, StackExchange, Web community search).
- **`engine/text_processor.py`**: Lexical entropy, workaround severity, and economic gravitation detection.
- **`engine/clusterer.py`**: Hybrid TF-IDF and topic ontology semantic convergence engine.
- **`engine/scorer.py`**: Composite Problem Resonance Score ($R_i = w_c C_i + w_f F_i + w_e E_i + w_s S_i$).
- **`engine/synthesizer.py`**: Synthesizes problem briefs, root causes, workaround duct-tape, and minimum viable software wedges.
- **`dashboard/generator.py`**: Compiles standalone, zero-dependency HTML Cognitive Substrates.
- **`storage/db.py`**: SQLite local persistence layer.
>>>>>>> 5df54a6 (chore(autosave): milestone:private-first-autosave-vault [29 files: .gitignore, README.md, config.py, dashboard/__init__.py (+25 more)])
