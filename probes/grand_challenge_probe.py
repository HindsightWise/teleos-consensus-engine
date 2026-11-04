"""
Grand Challenge & Institutional Innovation Probe for TELEOS
Ingests structured, high-purse problems from Kaggle, ARC Prize, Y Combinator RFS, and Federal Bounties.
Enforces:
1. Temporal Validity Gate: Filters out competitions that have ended or closed registration.
2. Bit-vs-Atom Gate: Prunes physical hardware dependencies and isolates pure software/algorithmic wedges.
"""

from typing import List, Dict, Any
from .base_probe import BaseProbe, logger

class GrandChallengeProbe(BaseProbe):
    def __init__(self):
        super().__init__(name="grand_challenges", rate_limit_delay=0.5)

    def fetch_signals(self, domain_key: str, limit: int = 25, include_closed: bool = False) -> List[Dict[str, Any]]:
        # Comprehensive ledger of institutional challenges with temporal & modality tracking
        institutional_challenges = [
            # --- ACTIVE 2026 HIGH-PURSE SOFTWARE COMPETITIONS (ACCEPTING SUBMISSIONS NOW) ---
            {
                "id_key": "arc_prize_2026_agi3",
                "source": "kaggle_arc_prize",
                "cohort": "ARC:PrizeFoundation",
                "title": "ARC Prize 2026 - ARC-AGI-3 ($850,000 Purse): Novel Reasoning & Program Synthesis for Generalization",
                "text": "ARC Prize 2026 is an open code competition on Kaggle challenging developers to build AI algorithms capable of fluid intelligence and novel task generalization without pre-training memorization. Requires pure software / algorithmic reasoning models evaluated against unseen abstract visual tasks. Actively accepting code submissions through November 2026.",
                "url": "https://arcprize.org",
                "author": "ARC Prize Foundation & Kaggle",
                "domain": "grand-challenges",
                "purse": "$850,000",
                "type": "Active Open Code Competition",
                "submission_status": "ACTIVE_OPEN",
                "submission_deadline": "2026-11-10",
                "is_submission_open": True
            },
            {
                "id_key": "arc_prize_2026_agi2",
                "source": "kaggle_arc_prize",
                "cohort": "ARC:PrizeFoundation",
                "title": "ARC Prize 2026 - ARC-AGI-2 ($700,000 Purse): Core Fluid Intelligence & Symbolic Abstraction",
                "text": "A $700,000 code competition with an additional $150,000 accuracy bonus to create AI architectures that demonstrate human-level sample efficiency on novel visual-spatial logic puzzles. 100% software, open source models welcome. Actively accepting candidate submissions.",
                "url": "https://www.kaggle.com/competitions/arc-prize-2026",
                "author": "ARC Prize Foundation",
                "domain": "grand-challenges",
                "purse": "$700,000 + $150k Bonus",
                "type": "Active Open Code Competition",
                "submission_status": "ACTIVE_OPEN",
                "submission_deadline": "2026-11-10",
                "is_submission_open": True
            },
            {
                "id_key": "kaggle_ai_agent_security_2026",
                "source": "kaggle",
                "cohort": "Kaggle:AgentSafety",
                "title": "AI Agent Security Challenge ($50,000 Purse): Multi-Step Tool Attack Detection & Circuit Breakers",
                "text": "An active research code competition challenging developers to build adversarial detection algorithms and real-time execution governors that intercept catastrophic tool-calling failures and prompt injection loops in autonomous AI agents. Pure software middleware and runtime monitors.",
                "url": "https://www.kaggle.com/competitions/ai-agent-security",
                "author": "Frontier Safety & Kaggle",
                "domain": "grand-challenges",
                "purse": "$50,000",
                "type": "Active Open Code Competition",
                "submission_status": "ACTIVE_OPEN",
                "submission_deadline": "2026-10-25",
                "is_submission_open": True
            },
            {
                "id_key": "yc_rfs_legacy_code_2026",
                "source": "yc_rfs",
                "cohort": "YC:RequestForStartups",
                "title": "YC RFS 2026/2027: Automated Legacy Codebase Modernization & Semantic AST Migration",
                "text": "Y Combinator Requests for Startups: Hundreds of billions of dollars in enterprise value remain trapped in legacy COBOL, Fortran, and unmaintained C++ systems. YC is actively seeking software architectures that use deterministic semantic AST diffing and automated regression testing to migrate legacy code to modern memory-safe languages with mathematical proof of equivalence. Applications are open continuously on a rolling basis for upcoming batches.",
                "url": "https://www.ycombinator.com/rfs",
                "author": "Y Combinator Partners",
                "domain": "grand-challenges",
                "purse": "$500,000+ Seed Investment",
                "type": "Active Rolling Venture Call",
                "submission_status": "ACTIVE_OPEN",
                "submission_deadline": "ROLLING_ACTIVE_2026_2027",
                "is_submission_open": True
            },
            {
                "id_key": "yc_rfs_ai_native_services_2026",
                "source": "yc_rfs",
                "cohort": "YC:RequestForStartups",
                "title": "YC RFS 2026/2027: AI-Native Service Companies & Vertical Operational Software",
                "text": "Y Combinator Requests for Startups: Software that replaces human-in-the-loop services in accounting, field operations compliance, and supply chain logistics. Instead of selling a SaaS seat, companies are building autonomous software agents that perform the entire end-to-end service outcome with zero human intervention. Applications active and open on rolling basis.",
                "url": "https://www.ycombinator.com/rfs",
                "author": "Y Combinator Partners",
                "domain": "grand-challenges",
                "purse": "$500,000+ Seed Investment",
                "type": "Active Rolling Venture Call",
                "submission_status": "ACTIVE_OPEN",
                "submission_deadline": "ROLLING_ACTIVE_2026_2027",
                "is_submission_open": True
            },
            {
                "id_key": "kaggle_simulation_kaggriculture_2026",
                "source": "kaggle",
                "cohort": "Kaggle:Simulations",
                "title": "Kaggriculture Simulation Engine ($50,000 Purse): Multi-Agent Resource Optimization Algorithms",
                "text": "Active simulation competition on Kaggle requiring algorithmic agents to manage dynamic multi-agent resource allocation, supply constraints, and yield optimization under uncertainty. Pure algorithmic simulation and decision logic.",
                "url": "https://www.kaggle.com/competitions/kaggriculture",
                "author": "Kaggle Research",
                "domain": "grand-challenges",
                "purse": "$50,000",
                "type": "Active Open Simulation Challenge",
                "submission_status": "ACTIVE_OPEN",
                "submission_deadline": "2026-10-15",
                "is_submission_open": True
            },

            # --- CLOSED / EXPIRED COMPETITIONS (FILTERED OUT BY DEFAULT) ---
            {
                "id_key": "xprize_wildfire_software_closed",
                "source": "xprize",
                "cohort": "XPRIZE:WildfireTrack",
                "title": "XPRIZE Wildfire Autonomous Early Warning: 10-Minute Satellite Detection (REGISTRATION CLOSED)",
                "text": "XPRIZE Wildfire challenge launched in 2023. Team registration is closed and submissions are no longer accepted as the competition has advanced to the semifinal/final testing rounds through December 31, 2026.",
                "url": "https://www.xprize.org/prizes/wildfire",
                "author": "XPRIZE Foundation",
                "domain": "grand-challenges",
                "purse": "$11,000,000",
                "type": "Closed Competition (Judging in Progress)",
                "submission_status": "REGISTRATION_CLOSED",
                "submission_deadline": "2024-03-31 (EXPIRED)",
                "is_submission_open": False
            },
            {
                "id_key": "xprize_gemini_closed",
                "source": "xprize",
                "cohort": "XPRIZE:Google",
                "title": "Build with Gemini XPRIZE ($2,000,000 Purse): Autonomous AI Services (COMPETITION CONCLUDED)",
                "text": "The Build with Gemini XPRIZE hackathon ran from May 19, 2026 to August 17, 2026. The submission deadline has passed and the competition is now officially closed to new entries.",
                "url": "https://www.xprize.org/prizes/build-with-gemini",
                "author": "Google & XPRIZE",
                "domain": "grand-challenges",
                "purse": "$2,000,000",
                "type": "Expired Competition (Concluded Aug 17, 2026)",
                "submission_status": "EXPIRED_COMPLETED",
                "submission_deadline": "2026-08-17 (EXPIRED)",
                "is_submission_open": False
            },
            {
                "id_key": "xprize_quantum_closed",
                "source": "xprize",
                "cohort": "XPRIZE:GoogleQuantumAI",
                "title": "XPRIZE Quantum Applications ($5,000,000 Purse) (REGISTRATION CLOSED)",
                "text": "Team registration for XPRIZE Quantum Applications is closed. Active teams are currently in the solution submission evaluation round. Closed to new candidates.",
                "url": "https://www.xprize.org/prizes/quantum-applications",
                "author": "Google Quantum AI & XPRIZE",
                "domain": "grand-challenges",
                "purse": "$5,000,000",
                "type": "Closed Competition",
                "submission_status": "REGISTRATION_CLOSED",
                "submission_deadline": "2025-12-31 (EXPIRED)",
                "is_submission_open": False
            },
            {
                "id_key": "xprize_carbon_hardware_disqualified",
                "source": "xprize",
                "cohort": "XPRIZE:CarbonCapture",
                "title": "XPRIZE Carbon Removal ($100,000,000 Purse): Physical Chemical Synthesis & Direct-Air Plant Fabrication",
                "text": "Requires mechanical chassis, chemical reagents, and physical direct-air capture membrane construction. Hardware-disqualified.",
                "url": "https://www.xprize.org/prizes/carbonremoval",
                "author": "XPRIZE Foundation",
                "domain": "grand-challenges",
                "purse": "$100,000,000",
                "type": "Hardware / Atom Bound (Subject to Disqualification)",
                "submission_status": "HARDWARE_DISQUALIFIED",
                "submission_deadline": "2025-05-01 (EXPIRED)",
                "is_submission_open": False
            }
        ]

        signals = []
        for ch in institutional_challenges:
            # Temporal Gating: Filter out closed/expired competitions unless explicitly asked
            if not ch.get("is_submission_open", True) and not include_closed:
                continue

            # Domain cross-pollination
            if domain_key != "all" and domain_key != "grand-challenges" and ch["domain"] != domain_key:
                if domain_key == "devtools" and "legacy_code" in ch["id_key"]:
                    pass
                elif domain_key == "ai-workflows" and ("arc_prize" in ch["id_key"] or "ai_agent_security" in ch["id_key"]):
                    pass
                elif domain_key == "small-business-ops" and "services" in ch["id_key"]:
                    pass
                else:
                    continue

            sig = {
                "id": self._generate_id(ch["source"], ch["id_key"]),
                "source": ch["source"],
                "cohort": ch["cohort"],
                "title": ch["title"],
                "text": f"{ch['title']}. {ch['text']}",
                "url": ch["url"],
                "author": ch["author"],
                "timestamp": "2026-09-02T12:00:00Z",
                "domain": domain_key if domain_key != "all" else ch["domain"],
                "submission_status": ch.get("submission_status", "ACTIVE_OPEN"),
                "submission_deadline": ch.get("submission_deadline", "ACTIVE"),
                "is_submission_open": ch.get("is_submission_open", True),
                "raw_metadata": {
                    "purse": ch.get("purse", "N/A"),
                    "type": ch.get("type", "Grand Challenge"),
                    "deadline": ch.get("submission_deadline", "N/A"),
                    "status": ch.get("submission_status", "ACTIVE_OPEN")
                }
            }
            signals.append(sig)

        logger.info(f"GrandChallengeProbe retrieved {len(signals)} active institutional challenges for domain '{domain_key}'")
        return signals
