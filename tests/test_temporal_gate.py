"""
Unit tests for Temporal Submission Window Gating in TELEOS
Verifies that competitions past their submission deadline or closed to candidates
are strictly filtered out from active recommendation pipelines.
"""

import unittest
from engine.text_processor import TextProcessor
from engine.scorer import ProblemScorer
from probes.grand_challenge_probe import GrandChallengeProbe

class TestTemporalSubmissionGate(unittest.TestCase):
    def setUp(self):
        self.processor = TextProcessor()
        self.scorer = ProblemScorer()
        self.probe = GrandChallengeProbe()

    def test_detect_closed_submission_phrases(self):
        closed_texts = [
            "Team registration closed in early 2024 for the competition.",
            "Submissions are closed for this hackathon track.",
            "The submission deadline has passed, winners will be announced soon.",
            "This competition has ended and is closed for new entries."
        ]
        for t in closed_texts:
            scores = self.processor.extract_pain_scores(t)
            self.assertFalse(scores["is_submission_open"], f"Failed to detect closed status for: '{t}'")
            self.assertEqual(scores["submission_status"], "CLOSED_OR_EXPIRED")

    def test_detect_active_open_submissions(self):
        open_texts = [
            "ARC Prize 2026 is an open code competition actively accepting candidate submissions.",
            "Join the Kaggle challenge, submissions open until November 2026.",
            "YC Requests for Startups accepts applications on a continuous rolling basis."
        ]
        for t in open_texts:
            scores = self.processor.extract_pain_scores(t)
            self.assertTrue(scores["is_submission_open"], f"Incorrectly marked open status as closed: '{t}'")
            self.assertEqual(scores["submission_status"], "ACTIVE_OPEN")

    def test_grand_challenge_probe_filters_closed_by_default(self):
        # By default, probe should only return active competitions
        active_signals = self.probe.fetch_signals("grand-challenges", include_closed=False)
        for s in active_signals:
            self.assertTrue(s.get("is_submission_open", True))
            self.assertNotIn("closed", s["title"].lower())
            self.assertNotIn("wildfire", s["title"].lower())

    def test_scorer_disqualifies_closed_competition_cluster(self):
        closed_cluster = {
            "id": "cluster_closed_test",
            "title": "Historical Hackathon",
            "domain": "grand-challenges",
            "consensus_score": 90.0,
            "friction_score": 60.0,
            "economic_score": 80.0,
            "member_signals": [
                {
                    "text": "Team registration closed back in 2023.",
                    "is_software_eligible": True,
                    "is_submission_open": False
                }
            ]
        }
        scored = self.scorer.score_cluster(closed_cluster)
        self.assertFalse(scored["is_submission_open"])
        self.assertEqual(scored["resonance_score"], 0.0)
        self.assertEqual(scored["status"], "EXPIRED_COMPETITION")

if __name__ == "__main__":
    unittest.main()
