"""
End-to-end integration test for TELEOS.
Verifies signal processing, database storage, clustering, scoring, and HTML dashboard compilation.
"""

import sys
import unittest
import tempfile
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from storage.db import TeleosDB
from engine.text_processor import TextProcessor
from engine.clusterer import ConsensusClusterer
from engine.scorer import ProblemScorer
from engine.synthesizer import ProblemSynthesizer
from dashboard.generator import SubstrateGenerator
from probes.web_probe import WebProbe

class TestTeleosEndToEnd(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_vault.sqlite"
        self.html_path = Path(self.temp_dir.name) / "test_substrate.html"
        self.db = TeleosDB(db_path=self.db_path)

    def tearDown(self):
        self.db.close()
        self.temp_dir.cleanup()

    def test_full_pipeline_flow(self):
        probe = WebProbe()
        signals = probe.fetch_signals("devtools", limit=10)
        self.assertGreater(len(signals), 0)

        # 1. Text processing
        processor = TextProcessor()
        for s in signals:
            scores = processor.extract_pain_scores(s["text"])
            s.update(scores)

        # 2. DB insertion
        self.db.insert_signals_bulk(signals)
        stored_signals = self.db.get_signals_for_domain("devtools")
        self.assertEqual(len(stored_signals), len(signals))

        # 3. Consensus Clustering
        clusterer = ConsensusClusterer(similarity_threshold=0.15)
        clusters = clusterer.cluster_signals(signals)
        self.assertGreater(len(clusters), 0)

        # 4. Scoring & Synthesis
        scorer = ProblemScorer()
        synthesizer = ProblemSynthesizer()
        dossiers = []
        for cl in clusters:
            scored = scorer.score_cluster(cl)
            dossier = synthesizer.synthesize_dossier(scored)
            sig_ids = [s["id"] for s in cl["member_signals"]]
            self.db.insert_cluster(dossier, sig_ids)
            dossiers.append(dossier)

        self.assertEqual(len(dossiers), len(clusters))

        # 5. Dashboard Generation
        generator = SubstrateGenerator()
        html_out = generator.generate_html(dossiers, self.html_path)

        self.assertTrue(self.html_path.exists())
        self.assertIn("TELEOS // World Problem Consensus Engine", html_out)
        self.assertIn("Explorable Consensus Levers", html_out)
        self.assertIn("Verification", html_out)

if __name__ == "__main__":
    unittest.main()
