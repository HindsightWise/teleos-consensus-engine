"""
Unit tests for text processing, clustering, and consensus scoring.
"""

import unittest
from engine.text_processor import TextProcessor
from engine.clusterer import ConsensusClusterer
from engine.scorer import ProblemScorer

class TestConsensusEngine(unittest.TestCase):
    def setUp(self):
        self.processor = TextProcessor()
        self.clusterer = ConsensusClusterer(similarity_threshold=0.15)
        self.scorer = ProblemScorer()

    def test_pain_signature_extraction(self):
        text = "Our team spent hours dealing with a manual workaround because the pricing is ridiculous and charging an arm and a leg."
        scores = self.processor.extract_pain_scores(text)
        
        self.assertGreater(scores["pain_score"], 20.0)
        self.assertGreater(scores["workaround_score"], 15.0)
        self.assertGreater(scores["economic_score"], 15.0)

    def test_multi_cohort_consensus_elevation(self):
        # 3 signals sharing the same semantic issue from 3 distinct cohorts
        signals = [
            {
                "id": "sig_1",
                "source": "hacker_news",
                "cohort": "HN:Story",
                "title": "Local docker compose microservices setup is broken",
                "text": "Local docker compose environment setup breaks every Monday and developers waste hours fixing environment variables.",
                "domain": "devtools",
                "pain_score": 60.0,
                "economic_score": 40.0,
                "workaround_score": 50.0
            },
            {
                "id": "sig_2",
                "source": "github",
                "cohort": "GH:cli-repo",
                "title": "Docker compose local microservices mock environment failure",
                "text": "When running local microservices under docker compose, environment variables fail to sync and we waste hours debugging.",
                "domain": "devtools",
                "pain_score": 70.0,
                "economic_score": 30.0,
                "workaround_score": 60.0
            },
            {
                "id": "sig_3",
                "source": "stackoverflow",
                "cohort": "SO:Developer",
                "title": "Workaround for docker compose environment variable sync",
                "text": "Need a workaround for docker compose local environment variables when developing microservices.",
                "domain": "devtools",
                "pain_score": 50.0,
                "economic_score": 20.0,
                "workaround_score": 70.0
            }
        ]

        clusters = self.clusterer.cluster_signals(signals)
        self.assertEqual(len(clusters), 1)
        
        cl = clusters[0]
        # Triangulation across 3 cohorts must yield high consensus
        self.assertEqual(cl["cohort_count"], 3)
        self.assertGreaterEqual(cl["consensus_score"], 85.0)

        scored = self.scorer.score_cluster(cl)
        self.assertGreaterEqual(scored["resonance_score"], 65.0)

if __name__ == "__main__":
    unittest.main()
