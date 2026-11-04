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
