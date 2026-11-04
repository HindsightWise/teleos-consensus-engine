"""
Multi-Dimensional Problem Scoring Rubric for TELEOS
Computes composite Problem Resonance Score (R_i) across Consensus, Friction, Economics, and Solvability.
Enforces:
1. Strict Bit-vs-Atom Hardware Gate
2. Strict Temporal Submission Window Gate (Prunes expired/closed competitions)
"""

from typing import Dict, Any

try:
    from config import SCORING_WEIGHTS
except (ImportError, ValueError):
    from ..config import SCORING_WEIGHTS

class ProblemScorer:
    def __init__(self, weights: Dict[str, float] = None):
        self.weights = weights or SCORING_WEIGHTS

    def evaluate_builder_solvability(self, cluster: Dict[str, Any]) -> float:
        combined_text = " ".join(s["text"].lower() for s in cluster["member_signals"])
        
        software_keywords = [
            "api", "cli", "script", "json", "docker", "schema", "sync",
            "invoice", "pdf", "csv", "webhook", "pipeline", "cache", "prompt", "llm",
            "algorithm", "model", "vision", "telemetry", "simulation", "compiler"
        ]
        software_matches = sum(1 for kw in software_keywords if kw in combined_text)

        base_solvability = 75.0 + min(20.0, software_matches * 2.5)
        return max(30.0, min(95.0, base_solvability))

    def score_cluster(self, cluster: Dict[str, Any]) -> Dict[str, Any]:
        # Step 1: Check Bit-vs-Atom Hardware Gate
        eligible_signals = [s for s in cluster["member_signals"] if s.get("is_software_eligible", True)]
        if not eligible_signals:
            disqualified = dict(cluster)
            disqualified["feasibility_score"] = 0.0
            disqualified["resonance_score"] = 0.0
            disqualified["is_software_eligible"] = False
            disqualified["is_submission_open"] = False
            disqualified["modality"] = "HARDWARE_DISQUALIFIED"
            disqualified["tier"] = "DISQUALIFIED: HARDWARE-BOUND (Physical Fabrication)"
            disqualified["status"] = "DISQUALIFIED"
            return disqualified

        # Step 2: Check Temporal Submission Window Gate
        # If all member signals in this competition cluster are closed/expired, disqualify it
        has_open_submission = any(s.get("is_submission_open", True) for s in cluster["member_signals"])
        if not has_open_submission:
            closed_comp = dict(cluster)
            closed_comp["feasibility_score"] = 0.0
            closed_comp["resonance_score"] = 0.0
            closed_comp["is_software_eligible"] = True
            closed_comp["is_submission_open"] = False
            closed_comp["modality"] = "CLOSED_COMPETITION"
            closed_comp["tier"] = "DISQUALIFIED: SUBMISSION WINDOW CLOSED / EXPIRED DEADLINE"
            closed_comp["status"] = "EXPIRED_COMPETITION"
            return closed_comp

        # Check if any signal has hybrid modality
        has_hybrid = any(s.get("modality") == "HYBRID_SOFTWARE_WEDGE" for s in cluster["member_signals"])
        modality = "HYBRID_SOFTWARE_WEDGE" if has_hybrid else "SOFTWARE_ONLY"

        c_i = cluster["consensus_score"]
        f_i = max(cluster["friction_score"], cluster.get("workaround_score", 0.0))
        e_i = cluster["economic_score"]
        s_i = self.evaluate_builder_solvability(cluster)

        wc = self.weights["consensus_weight"]
        wf = self.weights["friction_weight"]
        we = self.weights["economic_weight"]
        ws = self.weights["feasibility_weight"]

        resonance_score = (wc * c_i) + (wf * f_i) + (we * e_i) + (ws * s_i)

        if resonance_score >= 75.0:
            tier = "Tier 1: Prime Alpha Wedge (High Consensus & Severe Friction)"
            status = "IMMEDIATE BUILD CANDIDATE"
        elif resonance_score >= 55.0:
            tier = "Tier 2: Emerging Friction (High Potential / Expanding Need)"
            status = "VALIDATION READY"
        else:
            tier = "Tier 3: Latent Signal (Single-Cohort or Nascent Problem)"
            status = "MONITORING"

        scored = dict(cluster)
        scored["feasibility_score"] = round(s_i, 1)
        scored["resonance_score"] = round(resonance_score, 1)
        scored["is_software_eligible"] = True
        scored["is_submission_open"] = True
        scored["modality"] = modality
        scored["tier"] = tier
        scored["status"] = status
        return scored
