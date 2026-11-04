"""
TELEOS Configuration & Domain Taxonomy
Defines high-signal pain signatures, domain search templates, scoring weights,
strict Bit-vs-Atom (Software vs Hardware) gating wordbanks,
and Temporal Validity (Active Submission vs Expired) exclusion patterns.
"""

from dataclasses import dataclass, field
from typing import Dict, List

@dataclass
class DomainConfig:
    name: str
    description: str
    target_subreddits: List[str]
    hn_keywords: List[str]
    github_topics: List[str]
    search_queries: List[str]

# Core Domain Definitions
DOMAINS: Dict[str, DomainConfig] = {
    "grand-challenges": DomainConfig(
        name="Active Grand Challenges & Institutional Bounties",
        description="High-purse verified world problems currently accepting submissions from Kaggle, ARC Prize, YC RFS, and Open Innovation.",
        target_subreddits=["startups", "datascience", "computervision"],
        hn_keywords=[
            "ARC Prize 2026", "Kaggle code competition prize open",
            "YC Request for Startups", "open innovation software bounty active"
        ],
        github_topics=["arc-prize", "grand-challenge", "benchmark", "ai-prize"],
        search_queries=[
            '"ARC Prize" "2026" "kaggle"',
            '"Request for Startups" "2026" "software"',
            '"active competition" "kaggle" prize'
        ]
    ),
    "devtools": DomainConfig(
        name="Developer Tools & Infrastructure",
        description="Engineering friction, CI/CD bottlenecks, debugging pain, local environments, API integration.",
        target_subreddits=["webdev", "devops", "programming", "rust", "golang", "learnprogramming"],
        hn_keywords=[
            "developer experience broken", "CI/CD slow", "mocking APIs nightmare",
            "debugging distributed systems", "local development environment setup"
        ],
        github_topics=["developer-tools", "cli", "ci-cd", "testing", "monitoring"],
        search_queries=[
            '"nightmare to configure" developer tool',
            '"spent hours debugging" build error',
            '"why is there no tool to" developer',
            '"alternative to" "developer tool" "too complex"'
        ]
    ),
    "ai-workflows": DomainConfig(
        name="AI & Agentic Workflows",
        description="LLM orchestration, agent reliability, prompt drift, context window management, local inference, eval.",
        target_subreddits=["MachineLearning", "LocalLLaMA", "ArtificialInteligence", "ChatGPTCoding", "LangChain"],
        hn_keywords=[
            "LLM hallucinations production", "agent orchestration fragile",
            "evaluating LLMs hard", "prompt drift monitoring", "RAG dirty retrieval"
        ],
        github_topics=["llm", "agents", "rag", "eval", "prompt-engineering"],
        search_queries=[
            '"production LLM" "nightmare"',
            '"agents fail in production" "workaround"',
            '"RAG retrieval is broken" "frustrated"',
            '"spending fortune on API" LLM alternative'
        ]
    ),
    "small-business-ops": DomainConfig(
        name="Small Business & Blue-Collar Operations",
        description="Scheduling, invoicing, inventory, field service dispatch, compliance, client follow-up.",
        target_subreddits=["smallbusiness", "Entrepreneur", "sweatystartup", "HVAC", "plumbing"],
        hn_keywords=[
            "small business software bloated", "field service dispatch nightmare",
            "invoicing manual follow up", "inventory sync broken"
        ],
        github_topics=["field-service", "invoicing", "dispatch", "small-business"],
        search_queries=[
            '"small business software is awful"',
            '"spent hours in QuickBooks" manual',
            '"nightmare dispatching contractors"',
            '"no good software for" trades'
        ]
    ),
    "data-ops": DomainConfig(
        name="Data Engineering & Pipeline Ops",
        description="ETL breakage, schema drift, slow queries, distributed processing overhead, unmaintained connectors.",
        target_subreddits=["dataengineering", "bigdata", "datascience", "PostgreSQL"],
        hn_keywords=[
            "schema drift broke pipeline", "dbt cloud pricing crazy",
            "Airflow dag debugging nightmare", "Kafka consumer lag production"
        ],
        github_topics=["data-engineering", "etl", "pipeline", "schema-drift"],
        search_queries=[
            '"data pipeline broke" silent',
            '"schema drift" manual fix',
            '"alternative to Airflow" too heavy',
            '"spending too much on Snowflake" query'
        ]
    )
}

# Pain Signature Dictionaries
PAIN_SIGNATURES: Dict[str, List[str]] = {
    "workaround_severe": [
        "hacked together a script", "manual spreadsheet", "we have a python script",
        "duct tape solution", "cron job that checks", "copy paste every morning",
        "built an internal tool", "workaround for now", "dirty hack", "glued together"
    ],
    "workaround_moderate": [
        "temporary fix", "using a webhook to", "export to csv and",
        "custom bash script", "not ideal but works", "manual export"
    ],
    "structural_blocker": [
        "nightmare to configure", "complete disaster", "pulling my hair out",
        "impossible to debug", "silent regression", "broke our pipeline",
        "hours debugging", "wasting hours", "no one has solved this",
        "why does this not exist", "abandoned tool", "breaks in production"
    ],
    "economic_friction": [
        "pricing is ridiculous", "cost increased 10x", "charging an arm and a leg",
        "looking for open source alternative", "enterprise tier required",
        "per-seat pricing is killing us", "spending thousands a month",
        "too expensive for small teams", "overpriced SaaS", "license fee"
    ]
}

# Strict Hardware Disqualifier Wordbank (Physical Atoms / Wet Labs / Machinery)
HARDWARE_DISQUALIFIERS: List[str] = [
    "robotics chassis", "drone chassis", "drone hardware", "quadcopter hardware", "physical drone",
    "mechanical arm", "hardware assembly", "cleanroom fabrication", "semiconductor fab",
    "wet lab", "chemical synthesis", "membrane filter", "direct-air capture plant",
    "battery chemistry", "battery cell", "clinical trials", "in-vivo testing",
    "physical sensor fabrication", "actuator design", "cnc machining", "injection molding",
    "physical machinery", "hardware prototype", "printed circuit board assembly", "pcba design"
]

# Strict Software Qualifier Wordbank (Bits / Algorithms / APIs / Agents)
SOFTWARE_QUALIFIERS: List[str] = [
    "algorithm", "api", "software", "cli", "sdk", "python", "rust", "neural network",
    "computer vision", "machine learning", "telemetry analytics", "data pipeline",
    "cloud microservice", "ast parsing", "compiler", "distributed systems", "database",
    "agentic loop", "rag", "eval framework", "llm middleware", "docker container",
    "web application", "json schema", "open source tool"
]

# Temporal Exclusion Wordbank (Expired Competitions / Submissions Closed)
TEMPORAL_EXCLUSION_PATTERNS: List[str] = [
    "registration closed", "registrations are closed", "registration is closed",
    "submissions closed", "submissions are closed", "submission window closed",
    "submission deadline has passed", "competition has ended", "competition concluded",
    "competition ended", "winners announced", "closed for new entries",
    "no longer accepting submissions", "no longer accepting applications",
    "past the submission deadline", "registration has ended"
]

# Multi-Dimensional Problem Resonance Weights
SCORING_WEIGHTS: Dict[str, float] = {
    "consensus_weight": 0.35,   # Multi-cohort convergence
    "friction_weight": 0.25,    # Emotional pain & manual workarounds
    "economic_weight": 0.25,    # Capital bounty / SaaS bleed
    "feasibility_weight": 0.15  # Builder solvability
}
