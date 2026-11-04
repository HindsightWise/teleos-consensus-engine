#!/usr/bin/env python3
"""
TELEOS // The World Problem Consensus & Idea Generation Engine
Main Command-Line Interface & Autonomous Orchestrator.
Equipped with Grand Challenge Probes, Strict Software Gating,
Interactive Terminal Cockpit, Local App Server, and Project Scaffolder.
"""

import sys
import os
import argparse
import json
from pathlib import Path
from typing import List, Dict, Any

# Ensure project root is in path
sys.path.insert(0, str(Path(__file__).parent))

from config import DOMAINS, SCORING_WEIGHTS
from storage.db import TeleosDB
from probes.hn_probe import HNProbe
from probes.github_probe import GitHubProbe
from probes.so_probe import StackOverflowProbe
from probes.web_probe import WebProbe
from probes.grand_challenge_probe import GrandChallengeProbe
from engine.text_processor import TextProcessor
from engine.clusterer import ConsensusClusterer
from engine.scorer import ProblemScorer
from engine.synthesizer import ProblemSynthesizer
from engine.scaffolder import ProjectScaffolder
from dashboard.generator import SubstrateGenerator

PROJECT_DIR = Path(__file__).parent
DEFAULT_HTML_PATH = PROJECT_DIR / "teleos_substrate.html"

def get_probes():
    return [
        HNProbe(),
        GitHubProbe(),
        StackOverflowProbe(),
        WebProbe(),
        GrandChallengeProbe()
    ]

def cmd_scan(args):
    db = TeleosDB()
    processor = TextProcessor()
    clusterer = ConsensusClusterer()
    scorer = ProblemScorer()
    synthesizer = ProblemSynthesizer()
    generator = SubstrateGenerator()

    domains_to_scan = list(DOMAINS.keys()) if args.domain == "all" else [args.domain]
    all_dossiers = []

    print(f"\n=======================================================================")
    print(f"  TELEOS: Autonomous World Problem Consensus Scan")
    print(f"  Scope: STRICT SOFTWARE-ONLY (Hardware-Disqualified)")
    print(f"  Domains: {', '.join(domains_to_scan)}")
    print(f"=======================================================================\n")

    for domain_key in domains_to_scan:
        print(f"[*] Ingesting multi-cohort signals for [{domain_key}]...")
        raw_signals = []
        probes = get_probes()

        for probe in probes:
            try:
                sigs = probe.fetch_signals(domain_key, limit=args.limit)
                raw_signals.extend(sigs)
            except Exception as e:
                print(f"  [!] Warning: probe {probe.name} encountered: {e}")

        print(f"  -> Retrieved {len(raw_signals)} raw signals across {len(probes)} probe sources.")

        # Process text, extract pain scores & execute Bit-vs-Atom Hardware Gate
        for s in raw_signals:
            scores = processor.extract_pain_scores(s["text"])
            s.update(scores)

        # Bulk insert signals into SQLite
        db.insert_signals_bulk(raw_signals)

        # Cluster into problem spaces
        print(f"  -> Executing semantic consensus clustering...")
        clusters = clusterer.cluster_signals(raw_signals)
        print(f"  -> Synthesized {len(clusters)} problem clusters.")

        # Clear old clusters for this domain before storing fresh filtered scan
        db.clear_domain_clusters(domain_key)

        # Score & Synthesize Dossiers with Hardware & Temporal Gates
        for cl in clusters:
            scored_cl = scorer.score_cluster(cl)
            
            # If user wants software only, prune hardware-disqualified clusters
            if not scored_cl.get("is_software_eligible", True) and not args.include_hardware:
                continue

            # Temporal Gate: If competition has closed submissions / expired deadline, prune
            if not scored_cl.get("is_submission_open", True) and not args.include_closed:
                continue

            dossier = synthesizer.synthesize_dossier(scored_cl)
            signal_ids = [s["id"] for s in cl["member_signals"]]
            
            # Save to database
            db.insert_cluster(dossier, signal_ids)
            all_dossiers.append(dossier)

    # Sort all dossiers by resonance score
    all_dossiers.sort(key=lambda d: d["resonance_score"], reverse=True)

    # Generate Cognitive Substrate HTML
    generator.generate_html(all_dossiers, DEFAULT_HTML_PATH)
    print(f"\n[+] Interactive Cognitive Substrate compiled: {DEFAULT_HTML_PATH}")

    # Mirror to conversation brain directory
    brain_dir = os.environ.get("BRAIN_DIR")
    if brain_dir and os.path.exists(brain_dir):
        brain_html = Path(brain_dir) / "teleos_substrate.html"
        generator.generate_html(all_dossiers, brain_html)
        print(f"[+] Synced to Conversation Brain: {brain_html}")

    # Display Top Results
    print("\n----------------------------------------------------------------------------------------------------------------------")
    print(f"{'TITLE':<48} | {'DOMAIN':<18} | {'RESONANCE':<9} | {'MODALITY':<18} | {'COHORTS'}")
    print("----------------------------------------------------------------------------------------------------------------------")
    for d in all_dossiers[:12]:
        title = d["title"][:45] + "..." if len(d["title"]) > 48 else d["title"]
        modality = d.get("modality", "SOFTWARE_ONLY")
        print(f"{title:<48} | {d['domain']:<18} | {d['resonance_score']:<9.1f} | {modality:<18} | {d['cohort_count']}")
    print("----------------------------------------------------------------------------------------------------------------------\n")

def cmd_list(args):
    db = TeleosDB()
    clusters = db.get_clusters(domain=args.domain, limit=args.limit)
    if not clusters:
        print("No problem clusters found in database. Run 'python teleos.py scan' first.")
        return

    print("\n----------------------------------------------------------------------------------------------------------------------")
    print(f"{'ID':<15} | {'TITLE':<45} | {'DOMAIN':<16} | {'RESONANCE':<9} | {'COHORTS'}")
    print("----------------------------------------------------------------------------------------------------------------------")
    for c in clusters:
        title = c["title"][:42] + "..." if len(c["title"]) > 45 else c["title"]
        print(f"{c['id']:<15} | {title:<45} | {c['domain']:<16} | {c['resonance_score']:<9.1f} | {c['cohort_count']}")
    print("----------------------------------------------------------------------------------------------------------------------\n")

def cmd_show(args):
    db = TeleosDB()
    clusters = db.get_clusters(limit=200)
    match = next((c for c in clusters if c["id"] == args.problem_id), None)
    if not match:
        print(f"Problem ID '{args.problem_id}' not found.")
        return

    print("\n" + "="*75)
    print(f"  PROBLEM DOSSIER: {match['title']}")
    print("="*75)
    print(f"Domain:            {match['domain']}")
    print(f"Resonance Score:   {match['resonance_score']} / 100")
    print(f"Consensus Score:   {match['consensus_score']} (Spanning {match['cohort_count']} distinct cohorts)")
    print(f"Friction Entropy:  {match['friction_score']}")
    print(f"Economic Gravity:  {match['economic_score']}")
    print(f"Software Wedge:    {match['feasibility_score']} (Scope: Pure Software)")
    print("\n[ROOT STRUCTURAL CAUSE]")
    print(f"  {match.get('root_cause')}")
    print("\n[CURRENT FRAGILE WORKAROUND]")
    print(f"  {match.get('workaround_pattern')}")
    print("\n[MINIMUM VIABLE SOFTWARE WEDGE]")
    print(f"  {match.get('primary_wedge')}")
    print("\n[VERIFIED SIGNALS & TESTIMONIALS]")
    for s in match.get("signals", [])[:5]:
        print(f"  • \"{s['text'][:160]}...\"")
        print(f"    Source: {s['cohort']} | {s['url']}\n")
    print("="*75 + "\n")

def cmd_scaffold(args):
    db = TeleosDB()
    clusters = db.get_clusters(limit=200)
    match = next((c for c in clusters if c["id"] == args.problem_id), None)
    if not match:
        print(f"Problem ID '{args.problem_id}' not found.")
        return

    scaffolder = ProjectScaffolder()
    project_dir = scaffolder.scaffold_solution(match)
    print(f"\n[+] Successfully scaffolded solution prototype at:")
    print(f"    {project_dir}")
    print(f"\nGenerated Files:")
    print(f"  • README.md: Comprehensive problem breakdown & exit strategy")
    print(f"  • solution.py: Runnable software wedge prototype")
    print(f"  • test_solution.py: Automated unit test harness\n")

def cmd_cockpit(args):
    from engine.cockpit import run_terminal_cockpit
    run_terminal_cockpit()

def cmd_serve(args):
    from engine.server import run_server
    run_server(port=args.port)

def main():
    parser = argparse.ArgumentParser(description="TELEOS // World Problem Consensus Engine")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Scan command
    scan_p = subparsers.add_parser("scan", help="Run multi-cohort consensus problem discovery scan")
    scan_p.add_argument("--domain", choices=list(DOMAINS.keys()) + ["all"], default="all", help="Target domain to scan")
    scan_p.add_argument("--limit", type=int, default=15, help="Max signals per probe")
    scan_p.add_argument("--include-hardware", action="store_true", help="Include hardware-disqualified problems (default: false)")
    scan_p.add_argument("--include-closed", action="store_true", help="Include competitions with closed registrations / expired deadlines (default: false)")

    # Cockpit command (Interactive Terminal UI)
    subparsers.add_parser("cockpit", help="Launch interactive Terminal Cockpit (TUI)")

    # Serve command (Local Web Application Server)
    serve_p = subparsers.add_parser("serve", help="Launch local web application server on localhost")
    serve_p.add_argument("--port", type=int, default=8765, help="Server port (default: 8765)")

    # Scaffold command (Generate solution code directly)
    scaffold_p = subparsers.add_parser("scaffold", help="Scaffold a new project in /scratch/ for a problem ID")
    scaffold_p.add_argument("problem_id", help="Cluster ID (e.g. cluster_23_grand-challenges)")

    # List command
    list_p = subparsers.add_parser("list", help="List discovered problem spaces")
    list_p.add_argument("--domain", choices=list(DOMAINS.keys()) + ["all"], default="all", help="Filter by domain")
    list_p.add_argument("--limit", type=int, default=20, help="Number of problems to display")

    # Show command
    show_p = subparsers.add_parser("show", help="Show deep forensic dossier for a problem ID")
    show_p.add_argument("problem_id", help="Cluster ID (e.g. cluster_1_devtools)")

    args = parser.parse_args()
    if not args.command:
        # Default to interactive cockpit if no command specified!
        from engine.cockpit import run_terminal_cockpit
        run_terminal_cockpit()
        return

    if args.command == "scan":
        cmd_scan(args)
    elif args.command == "cockpit":
        cmd_cockpit(args)
    elif args.command == "serve":
        cmd_serve(args)
    elif args.command == "scaffold":
        cmd_scaffold(args)
    elif args.command == "list":
        cmd_list(args)
    elif args.command == "show":
        cmd_show(args)

if __name__ == "__main__":
    main()
