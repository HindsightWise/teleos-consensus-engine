"""
Unit tests for the Bit-vs-Atom Hardware Disqualification Gate.
Verifies that hardware-bound problems are strictly pruned while pure software
and hybrid software wedges pass with elevated feasibility.
"""

import unittest
from engine.text_processor import TextProcessor
from engine.scorer import ProblemScorer

class TestSoftwareGate(unittest.TestCase):
    def setUp(self):
        self.processor = TextProcessor()
        self.scorer = ProblemScorer()

    def test_pure_hardware_rejection(self):
        hardware_text = (
            "We are building a new robotics chassis and direct-air capture physical filter "
            "requiring wet lab chemical synthesis and semiconductor cleanroom fabrication."
        )
        modality = self.processor.classify_execution_modality(hardware_text)
        self.assertEqual(modality["modality"], "HARDWARE_DISQUALIFIED")
        self.assertFalse(modality["is_software_eligible"])

        # Test Scorer rejects it
        mock_cluster = {
            "cluster_id": "cluster_hw_test",
            "domain": "grand-challenges",
            "consensus_score": 90.0,
            "friction_score": 80.0,
            "economic_score": 100.0,
            "member_signals": [
                {
                    "text": hardware_text,
                    "is_software_eligible": False,
                    "modality": "HARDWARE_DISQUALIFIED"
                }
            ]
        }
        scored = self.scorer.score_cluster(mock_cluster)
        self.assertEqual(scored["resonance_score"], 0.0)
        self.assertEqual(scored["status"], "DISQUALIFIED")
        self.assertIn("HARDWARE-BOUND", scored["tier"])

    def test_pure_software_approval(self):
        software_text = (
            "Google Quantum AI and XPRIZE challenge teams to design novel quantum algorithms "
            "and computational simulation software and compilers to solve logistics optimization."
        )
        modality = self.processor.classify_execution_modality(software_text)
        self.assertEqual(modality["modality"], "SOFTWARE_ONLY")
        self.assertTrue(modality["is_software_eligible"])

        mock_cluster = {
            "cluster_id": "cluster_sw_test",
            "domain": "grand-challenges",
            "consensus_score": 85.0,
            "friction_score": 60.0,
            "economic_score": 90.0,
            "member_signals": [
                {
                    "text": software_text,
                    "is_software_eligible": True,
                    "modality": "SOFTWARE_ONLY"
                }
            ]
        }
        scored = self.scorer.score_cluster(mock_cluster)
        self.assertGreater(scored["resonance_score"], 60.0)
        self.assertEqual(scored["is_software_eligible"], True)

    def test_hybrid_distillation(self):
        hybrid_text = (
            "Wildfire detection using drone hardware and satellite telemetry with autonomous "
            "computer vision models and predictive spread algorithms."
        )
        modality = self.processor.classify_execution_modality(hybrid_text)
        self.assertEqual(modality["modality"], "HYBRID_SOFTWARE_WEDGE")
        self.assertTrue(modality["is_software_eligible"])

if __name__ == "__main__":
    unittest.main()
