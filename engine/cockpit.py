"""
Interactive Terminal Cockpit for TELEOS
Provides a rich, zero-dependency ANSI Terminal User Interface for browsing problems,
inspecting forensic citations, and scaffolding solutions directly in the terminal.
"""

import sys
import os
from typing import List, Dict, Any
from storage.db import TeleosDB
from engine.scaffolder import ProjectScaffolder

# ANSI Styling
C_RESET = "\033[0m"
C_BOLD = "\033[1m"
C_DIM = "\033[2m"
C_CYAN = "\033[36m"
C_GREEN = "\033[32m"
C_YELLOW = "\033[33m"
C_PURPLE = "\033[35m"
C_RED = "\033[31m"
C_BLUE = "\033[34m"
C_WHITE = "\033[37m"

def clear_screen():
    """Clears the terminal screen cleanly using ANSI escape codes without spawning subprocesses."""
    if sys.stdout.isatty():
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()
    else:
        print("\n" + "=" * 90)

def render_meter(score: float, width: int = 12) -> str:
    filled = int(round((score / 100.0) * width))
    empty = width - filled
    if score >= 75.0:
        color = C_GREEN
    elif score >= 55.0:
        color = C_YELLOW
    else:
        color = C_DIM
    return f"{color}{'█' * filled}{'░' * empty}{C_RESET} {score:>4.1f}"

def run_terminal_cockpit():
    db = TeleosDB()
    scaffolder = ProjectScaffolder()

    while True:
        clusters = db.get_clusters(limit=15)
        if not clusters:
            print("\n[!] No problem clusters discovered yet. Run 'teleos.py scan' first.")
            return

        clear_screen()

        print(f"{C_BOLD}{C_CYAN}╔═══════════════════════════════════════════════════════════════════════════════════════════╗{C_RESET}")
        print(f"{C_BOLD}{C_CYAN}║                     TELEOS // WORLD PROBLEM CONSENSUS COCKPIT                             ║{C_RESET}")
        print(f"{C_BOLD}{C_CYAN}║             HARMONIC MULTI-COHORT TRIANGULATION • 100% SOFTWARE SCOPE                     ║{C_RESET}")
        print(f"{C_BOLD}{C_CYAN}╚═══════════════════════════════════════════════════════════════════════════════════════════╝{C_RESET}\n")

        print(f"{C_BOLD}{'#':<3} | {'RESONANCE':<18} | {'DOMAIN':<18} | {'OPPORTUNITY TITLE':<45}{C_RESET}")
        print("-" * 90)

        for idx, c in enumerate(clusters[:10], start=1):
            meter = render_meter(c["resonance_score"])
            domain_clean = c["domain"]
            if len(domain_clean) > 18:
                domain_clean = domain_clean[:17] + "…"
            domain_str = f"{C_BLUE}{domain_clean:<18}{C_RESET}"
            title_str = c["title"][:42] + "..." if len(c["title"]) > 45 else c["title"]
            print(f"{C_BOLD}{idx:<3}{C_RESET} | {meter} | {domain_str} | {C_WHITE}{title_str:<45}{C_RESET}")

        print("-" * 90)
        print(f"{C_DIM}Options: [1-10] Inspect Problem & Forensic Citations  |  [S <#>] Scaffold Solution  |  [Q] Exit{C_RESET}\n")

        try:
            choice = input(f"{C_BOLD}{C_CYAN}Cockpit > {C_RESET}").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting Cockpit.")
            break

        if choice in ["q", "exit", "quit"]:
            print("Exiting Cockpit.")
            break

        if choice.startswith("s ") and choice[2:].strip().isdigit():
            idx = int(choice[2:].strip())
            if 1 <= idx <= len(clusters):
                target = clusters[idx - 1]
                print(f"\n[*] Scaffolding solution prototype for: {C_BOLD}{target['title']}{C_RESET}")
                path = scaffolder.scaffold_solution(target)
                print(f"{C_GREEN}[+] Solution successfully scaffolded at:{C_RESET} {path}")
                print(f"    - README.md: Architecture & Breakdown")
                print(f"    - solution.py: Functional starter engine")
                print(f"    - test_solution.py: Automated test harness")
                input("\nPress Enter to return to Cockpit...")
                continue

        if choice.isdigit() and 1 <= int(choice) <= len(clusters):
            idx = int(choice)
            target = clusters[idx - 1]

            clear_screen()
            print(f"{C_BOLD}{C_PURPLE}═══════════════════════════════════════════════════════════════════════════════════════════{C_RESET}")
            print(f"  {C_BOLD}FORENSIC DOSSIER #{idx}: {target['title']}{C_RESET}")
            print(f"{C_BOLD}{C_PURPLE}═══════════════════════════════════════════════════════════════════════════════════════════{C_RESET}")
            print(f"Domain:            {C_CYAN}{target['domain']}{C_RESET}")
            print(f"Resonance Score:   {render_meter(target['resonance_score'])}")
            print(f"Consensus Score:   {render_meter(target['consensus_score'])} (Verified across {target['cohort_count']} distinct cohorts)")
            print(f"Friction Entropy:  {render_meter(target['friction_score'])}")
            print(f"Economic Gravity:  {render_meter(target['economic_score'])}")
            print(f"Software Feasibility: {render_meter(target['feasibility_score'])} (Scope: 100% Software)")

            print(f"\n{C_BOLD}[THE ROOT STRUCTURAL FRICTION]{C_RESET}")
            print(f"  {target.get('root_cause', 'N/A')}")

            print(f"\n{C_BOLD}[CURRENT FRAGILE WORKAROUND (\"SPREADSHEET DUCT-TAPE\")]{C_RESET}")
            print(f"  {target.get('workaround_pattern', 'N/A')}")

            print(f"\n{C_BOLD}{C_GREEN}[MINIMUM VIABLE SOFTWARE WEDGE]{C_RESET}")
            print(f"  {C_GREEN}{target.get('primary_wedge', 'N/A')}{C_RESET}")

            print(f"\n{C_BOLD}[VERIFIED USER CITATIONS & SOURCES]{C_RESET}")
            for s in target.get("signals", [])[:4]:
                print(f"  • \"{s['text'][:140]}...\"")
                print(f"    {C_DIM}Source: {s['cohort']} | {s['url']}{C_RESET}\n")

            print(f"{C_BOLD}{C_PURPLE}───────────────────────────────────────────────────────────────────────────────────────────{C_RESET}")
            action = input(f"Press [S] to Scaffold this project in /scratch/ or [Enter] to return: ").strip().lower()
            if action == "s":
                path = scaffolder.scaffold_solution(target)
                print(f"\n{C_GREEN}[+] Solution successfully scaffolded at:{C_RESET} {path}")
                input("Press Enter to continue...")
