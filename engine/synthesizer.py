"""
Problem Dossier & Solution Hypothesis Synthesizer for TELEOS
Synthesizes structured problem briefs, flawed current workarounds, and minimum viable software wedges.
Handles active institutional grand challenges (Kaggle ARC Prize, YC RFS, Open Innovation)
and highlights pure software execution wedges with active submission windows.
"""

from typing import Dict, List, Any
import re

class ProblemSynthesizer:
    def __init__(self):
        pass

    def synthesize_dossier(self, cluster: Dict[str, Any]) -> Dict[str, Any]:
        signals = cluster["member_signals"]
        domain = cluster["domain"]
        top_terms = cluster.get("top_terms", [])
        
        primary_signal = max(signals, key=lambda s: s.get("pain_score", 0.0) + len(s.get("text", "")))
        title = primary_signal.get("title", "")
        title = re.sub(r"^(?:Ask HN:|Show HN:|Comment on:)\s*", "", title).strip()
        if len(title) > 85:
            title = title[:82] + "..."

        modality = cluster.get("modality", "SOFTWARE_ONLY")
        is_grand_challenge = any(
            s.get("source") in ["xprize", "yc_rfs", "open_innovation", "kaggle_arc_prize", "kaggle"]
            for s in signals
        )
        submission_status = primary_signal.get("submission_status", "ACTIVE_OPEN")
        submission_deadline = primary_signal.get("submission_deadline", "ACTIVE")

        # Diagnostic Summary
        if is_grand_challenge:
            summary = (
                f"Active institutional grand challenge backed by verified prize capital/venture demand. "
                f"Cross-cohort validation across {cluster['cohort_count']} distinct sources ({', '.join(cluster['cohorts'][:3])}) "
                f"targeting {', '.join(top_terms[:3])}."
            )
        else:
            summary = (
                f"Cross-cohort consensus across {cluster['cohort_count']} distinct sources "
                f"({', '.join(cluster['cohorts'][:3])}) reveals chronic operational friction around "
                f"{', '.join(top_terms[:3])}."
            )

        # Diagnose the Root Structural Cause & Software Wedge
        if is_grand_challenge:
            root_cause = "Large-scale systemic bottleneck where traditional horizontal software is insufficient, creating massive economic demand for high-conviction algorithmic solutions."
            workaround = "Fragmented legacy tools, manual operational human workflows, or computationally intractable brute-force methods."
            title_lower = title.lower()
            if "arc" in title_lower or "fluid intelligence" in title_lower:
                wedge = "A program synthesis and discrete grid transformation engine that induces symbolic DSL programs to solve novel visual-spatial logic puzzles without LLM pretraining memorization."
            elif "security" in title_lower or "tool attack" in title_lower:
                wedge = "A runtime execution governor and adversarial interceptor that monitors tool-call state machines, detecting prompt injection loops and multi-step agent escalation."
            elif "legacy" in title_lower or "cobol" in title_lower:
                wedge = "An AST-driven semantic code transpilation engine with automated symbolic regression proofs to migrate legacy banking/airline codebases into safe Rust/Go."
            elif "cyber" in title_lower or "vulnerability" in title_lower:
                wedge = "An autonomous software vulnerability patch synthesizer that parses binary ASTs and validates patches in hermetic micro-sandboxes."
            elif "kaggriculture" in title_lower or "simulation" in title_lower:
                wedge = "A multi-agent simulation and resource allocation optimizer utilizing dynamic constraint programming under non-deterministic environmental drift."
            elif "quantum" in title_lower:
                wedge = "A specialized quantum algorithmic compiler or classical NISQ simulation pipeline optimizing combinatorial graph problems with zero hardware dependence."
            elif "wildfire" in title_lower:
                wedge = "An autonomous multi-spectral computer vision pipeline that ingests satellite thermal feeds to detect ignition and predict spread vectors in <10 minutes (pure software analytics)."
            else:
                wedge = "A purpose-built autonomous software service platform replacing bloated human manual workflows with verifiable agentic loops."
        elif domain == "devtools":
            root_cause = "Environment drift and disparity between local dev environments and remote production infrastructure, exacerbated by heavy container footprints and non-deterministic mock APIs."
            workaround = "Engineers spend hours per week restarting containers, writing unmaintained internal mock scripts, or pushing to remote CI just to test minor code branches."
            wedge = "A lightweight local daemon or CLI proxy that captures and replays RPC/HTTP contracts locally with zero RAM overhead and instant failure isolation."
        elif domain == "ai-workflows":
            root_cause = "Non-deterministic model output behavior, silent schema regressions during remote API weight updates, and fragile agentic loops that lack deterministic state boundaries."
            workaround = "Manual log review, ad-hoc prompt tweaking with bloated few-shot examples, and writing brittle retry loops without circuit-breaker governors."
            wedge = "An automated regression test runner with semantic AST schema diffing and strict token-budget circuit breakers built as a drop-in middleware."
        elif domain == "small-business-ops":
            root_cause = "Siloed legacy operational stacks where dispatch, invoicing, client communication, and inventory require manual double-entry across disconnected SaaS silos."
            workaround = "Manual export-to-CSV rituals, spreadsheet duct-tape formulas, paper dispatch clipboards, and hiring part-time admin staff just to reconcile payments."
            wedge = "A unified, single-binary operational hub with zero-latency SQLite storage, automated SMS/email dispatch parsing, and one-click Stripe/QuickBooks invoice reconciliation."
        elif domain == "data-ops":
            root_cause = "Upstream schema mutations silently polluting downstream analytics tables, coupled with heavyweight orchestration tools that introduce high latency and complex distributed state."
            workaround = "Slack alerts that get ignored until stakeholders complain, ad-hoc custom python cron jobs to scrub dirty rows, and expensive cloud data warehouse re-runs."
            wedge = "An in-stream schema contract validator that catches upstream field mutations at the ingestion boundary and quarantine-buffers anomalous payloads with automated alerting."
        else:
            root_cause = f"Systemic friction and fragmented workflows within {domain} requiring manual intervention."
            workaround = "Manual spreadsheet duct-tape and disparate, unmaintained scripts."
            wedge = "A lightweight, focused software utility delivering deterministic results with zero configuration friction."

        return {
            "id": cluster.get("id") or cluster.get("cluster_id") or "cluster_default",
            "title": title,
            "domain": domain,
            "resonance_score": cluster.get("resonance_score", 0.0),
            "consensus_score": cluster.get("consensus_score", 0.0),
            "friction_score": cluster.get("friction_score", 0.0),
            "economic_score": cluster.get("economic_score", 0.0),
            "feasibility_score": cluster.get("feasibility_score", 0.0),
            "cohort_count": cluster.get("cohort_count", 1),
            "cohorts": cluster.get("cohorts", []),
            "summary": summary,
            "root_cause": root_cause,
            "workaround_pattern": workaround,
            "primary_wedge": wedge,
            "modality": modality,
            "is_software_eligible": cluster.get("is_software_eligible", True),
            "is_submission_open": cluster.get("is_submission_open", True),
            "submission_status": submission_status,
            "submission_deadline": submission_deadline,
            "top_terms": top_terms,
            "signals": [
                {
                    "text": s.get("text", "")[:350],
                    "cohort": s.get("cohort", "Unknown"),
                    "url": s.get("url", "#"),
                    "pain_score": s.get("pain_score", 0.0),
                    "submission_status": s.get("submission_status", "ACTIVE_OPEN")
                }
                for s in signals
            ]
        }
