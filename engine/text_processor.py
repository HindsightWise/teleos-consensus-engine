"""
Text Processing & Pain Signature Extraction Engine for TELEOS
Normalizes unstructured community discussions and computes lexical entropy,
calibrated technical friction, economic capital gravity, the Bit-vs-Atom Hardware Gate,
and the Temporal Submission Validity Gate (Active vs Expired/Closed).
"""

import math
import re
from typing import Dict, List, Set, Tuple, Any
from collections import Counter

try:
    from config import (
        PAIN_SIGNATURES, HARDWARE_DISQUALIFIERS, SOFTWARE_QUALIFIERS,
        TEMPORAL_EXCLUSION_PATTERNS
    )
except (ImportError, ValueError):
    from ..config import (
        PAIN_SIGNATURES, HARDWARE_DISQUALIFIERS, SOFTWARE_QUALIFIERS,
        TEMPORAL_EXCLUSION_PATTERNS
    )

STOP_WORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and",
    "any", "are", "aren't", "as", "at", "be", "because", "been", "before", "being",
    "below", "between", "both", "but", "by", "can", "can't", "cannot", "could",
    "couldn't", "did", "didn't", "do", "does", "doesn't", "doing", "don't", "down",
    "during", "each", "few", "for", "from", "further", "had", "hadn't", "has",
    "hasn't", "have", "haven't", "having", "he", "he'd", "he'll", "he's", "her",
    "here", "here's", "hers", "herself", "him", "himself", "his", "how", "how's",
    "i", "i'd", "i'll", "i'm", "i've", "if", "in", "into", "is", "isn't", "it",
    "it's", "its", "itself", "let's", "me", "more", "most", "mustn't", "my",
    "myself", "no", "nor", "not", "of", "off", "on", "once", "only", "or",
    "other", "ought", "our", "ours", "ourselves", "out", "over", "own", "same",
    "shan't", "she", "she'd", "she'll", "she's", "should", "shouldn't", "so",
    "some", "such", "than", "that", "that's", "the", "their", "theirs", "them",
    "themselves", "then", "there", "there's", "these", "they", "they'd", "they'll",
    "they're", "they've", "this", "those", "through", "to", "too", "under", "until",
    "up", "very", "was", "wasn't", "we", "we'd", "we'll", "we're", "we've", "were",
    "weren't", "what", "what's", "when", "when's", "where", "where's", "which",
    "while", "who", "who's", "whom", "why", "why's", "with", "won't", "would",
    "wouldn't", "you", "you'd", "you'll", "you're", "you've", "your", "yours",
    "yourself", "yourselves"
}

TECHNICAL_FRICTION_PATTERNS = [
    "silently fails", "silent failure", "silent regression", "silent drift",
    "breaks in production", "production failure", "layer cache miss", "cache miss",
    "out of memory", "oom", "memory leak", "hours debugging", "wasting hours",
    "re-architect", "manual review", "downtime", "corrupted", "failed on edge cases",
    "dependency hell", "flaky test", "race condition", "deadlock", "timeout",
    "maintenance nightmare", "schema drift", "divergence", "unhandled exception"
]

class TextProcessor:
    def __init__(self):
        self.pain_patterns = {}
        for category, phrases in PAIN_SIGNATURES.items():
            compiled = [re.compile(r"\b" + re.escape(p) + r"\b", re.IGNORECASE) for p in phrases]
            self.pain_patterns[category] = compiled

        self.tech_friction_patterns = [
            re.compile(r"\b" + re.escape(p) + r"\b", re.IGNORECASE) for p in TECHNICAL_FRICTION_PATTERNS
        ]

        self.hardware_patterns = [
            re.compile(r"\b" + re.escape(term) + r"\b", re.IGNORECASE) for term in HARDWARE_DISQUALIFIERS
        ]
        self.software_patterns = [
            re.compile(r"\b" + re.escape(term) + r"\b", re.IGNORECASE) for term in SOFTWARE_QUALIFIERS
        ]
        self.temporal_patterns = [
            re.compile(r"\b" + re.escape(term) + r"\b", re.IGNORECASE) for term in TEMPORAL_EXCLUSION_PATTERNS
        ]

    def clean_text(self, text: str) -> str:
        text = re.sub(r"https?://\S+", "", text)
        text = re.sub(r"[^\w\s\$\-\'\"]", " ", text)
        return " ".join(text.split()).strip()

    def tokenize(self, text: str) -> List[str]:
        cleaned = self.clean_text(text).lower()
        words = re.findall(r"\b[a-z][a-z0-9\-\_]{2,}\b", cleaned)
        return [w for w in words if w not in STOP_WORDS]

    def extract_ngrams(self, tokens: List[str], n: int = 2) -> List[str]:
        if len(tokens) < n:
            return []
        return ["_".join(tokens[i:i+n]) for i in range(len(tokens) - n + 1)]

    def classify_execution_modality(self, text: str) -> Dict[str, Any]:
        lower = text.lower()

        hardware_matches = [p.pattern[2:-2] for p in self.hardware_patterns if p.search(lower)]
        software_matches = [p.pattern[2:-2] for p in self.software_patterns if p.search(lower)]

        hw_count = len(hardware_matches)
        sw_count = len(software_matches)

        if hw_count > 0 and sw_count == 0:
            return {
                "modality": "HARDWARE_DISQUALIFIED",
                "is_software_eligible": False,
                "hardware_matches": hardware_matches,
                "software_matches": software_matches,
                "reason": f"Disqualified due to physical hardware requirements: {', '.join(hardware_matches[:3])}"
            }
        elif hw_count > 0 and sw_count > 0:
            return {
                "modality": "HYBRID_SOFTWARE_WEDGE",
                "is_software_eligible": True,
                "hardware_matches": hardware_matches,
                "software_matches": software_matches,
                "reason": f"Hybrid problem: Physical dependencies ({', '.join(hardware_matches[:2])}) pruned to isolate pure computational wedge ({', '.join(software_matches[:3])})"
            }
        else:
            return {
                "modality": "SOFTWARE_ONLY",
                "is_software_eligible": True,
                "hardware_matches": [],
                "software_matches": software_matches,
                "reason": "Verified pure software/algorithmic scope."
            }

    def check_temporal_validity(self, text: str) -> Dict[str, Any]:
        lower = text.lower()
        for p in self.temporal_patterns:
            if p.search(lower):
                matched = p.pattern[2:-2]
                return {
                    "is_submission_open": False,
                    "submission_status": "CLOSED_OR_EXPIRED",
                    "temporal_reason": f"Submission window closed (matched: '{matched}')"
                }
        return {
            "is_submission_open": True,
            "submission_status": "ACTIVE_OPEN",
            "temporal_reason": "Active submission window"
        }

    def extract_pain_scores(self, text: str) -> Dict[str, Any]:
        lower = text.lower()
        
        # 1. Workaround Matches
        workaround_count = 0
        for pattern in self.pain_patterns["workaround_severe"]:
            if pattern.search(lower):
                workaround_count += 3
        for pattern in self.pain_patterns["workaround_moderate"]:
            if pattern.search(lower):
                workaround_count += 1

        # 2. Structural & Technical Friction Matches
        structural_count = 0
        for pattern in self.pain_patterns["structural_blocker"]:
            if pattern.search(lower):
                structural_count += 3
        for pattern in self.tech_friction_patterns:
            if pattern.search(lower):
                structural_count += 2

        # 3. Asymptotic Sigmoid Saturation for Friction
        total_friction_k = structural_count + workaround_count
        if total_friction_k > 0:
            friction_score = 100.0 * (1.0 - math.exp(-0.40 * total_friction_k))
        else:
            friction_score = 35.0

        workaround_score = min(100.0, 100.0 * (1.0 - math.exp(-0.35 * max(1, workaround_count))))

        # 4. Economic Gravitation & Capital Bounties
        economic_score = 30.0
        
        bounty_match = re.search(r"\$(\d+)(?:\s*(?:million|m|billion)|\,000\,000|\,000|\s*seed|\s*prize|\s*bounty)", lower)
        if bounty_match or "prize purse" in lower or "request for startups" in lower or "bounty" in lower:
            economic_score = 95.0
        else:
            economic_count = 0
            for pattern in self.pain_patterns["economic_friction"]:
                if pattern.search(lower):
                    economic_count += 2
            if re.search(r"\$\d+|\d+\s*(?:dollars|usd|month|year)", lower):
                economic_count += 2
            if economic_count > 0:
                economic_score = min(90.0, 50.0 + (economic_count * 15.0))

        # Modality check (Bit-vs-Atom)
        modality_info = self.classify_execution_modality(text)

        # Temporal validity check (Active vs Expired)
        temporal_info = self.check_temporal_validity(text)

        return {
            "pain_score": round(min(100.0, friction_score), 1),
            "economic_score": round(min(100.0, economic_score), 1),
            "workaround_score": round(min(100.0, workaround_score), 1),
            "modality": modality_info["modality"],
            "is_software_eligible": modality_info["is_software_eligible"],
            "modality_reason": modality_info["reason"],
            "is_submission_open": temporal_info["is_submission_open"],
            "submission_status": temporal_info["submission_status"],
            "temporal_reason": temporal_info["temporal_reason"]
        }
