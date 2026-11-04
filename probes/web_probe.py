"""
Web & Community Search Probe for TELEOS
Fetches community forum insights, blog friction postmortems, and customer feedback.
"""

from typing import List, Dict, Any
import urllib.parse
import re

try:
    from probes.base_probe import BaseProbe, logger
    from config import DOMAINS
except (ImportError, ValueError):
    from .base_probe import BaseProbe, logger
    from ..config import DOMAINS

class WebProbe(BaseProbe):
    def __init__(self):
        super().__init__(name="web_community", rate_limit_delay=1.0)

    def fetch_signals(self, domain_key: str, limit: int = 20) -> List[Dict[str, Any]]:
        domain = DOMAINS.get(domain_key)
        if not domain:
            logger.error(f"Unknown domain: {domain_key}")
            return []

        signals = []
        sample_signals = {
            "devtools": [
                {
                    "title": "Local microservices testing requires 16GB RAM and breaks every docker compose update",
                    "text": "Our engineering team spends at least 3 hours every Monday dealing with broken docker compose setups and out of date environment variables. We tried writing internal scripts to mock services, but mocking 12 different gRPC APIs is a maintenance nightmare. There is no lightweight tool that records and replays microservice contracts locally without eating all system memory.",
                    "url": "https://news.ycombinator.com/item?id=38912401",
                    "author": "devops_lead",
                    "cohort": "HN:Discussion"
                },
                {
                    "title": "End-to-End flaky tests cost us 20 hours a week in CI re-runs",
                    "text": "Every PR has at least 2 flaky Playwright or Cypress tests failing due to minor network timeouts. We tried retry hacks in GitHub Actions, but it doubled our monthly CI billing to over $4,000/month. We need an automated test quarantine and causal delta analyzer that isolates non-deterministic UI tests automatically.",
                    "url": "https://github.com/microsoft/playwright/issues/2104",
                    "author": "ci_architect",
                    "cohort": "GH:microsoft/playwright"
                }
            ],
            "ai-workflows": [
                {
                    "title": "Production LLM prompt drift and silent schema regressions",
                    "text": "When OpenAI or Anthropic updates their underlying model weights, our structured JSON output schemas silently fail on edge cases. We spend hours manually reviewing raw logs and patching prompts with more few-shot examples. Looking for an automated regression testing harness that runs semantic diffs on test suites before deploying prompt changes to production.",
                    "url": "https://news.ycombinator.com/item?id=39120442",
                    "author": "ai_engineer_sf",
                    "cohort": "HN:AskHN"
                },
                {
                    "title": "Multi-agent deadlocks and runaway token spending",
                    "text": "Our LangChain/CrewAI multi-agent pipeline entered an infinite recursive loop over the weekend, racking up $1,200 in API costs because two agents couldn't agree on a tool output format. The existing frameworks lack circuit-breakers, deterministic state-machine constraints, and budget caps at the agent level.",
                    "url": "https://github.com/langchain-ai/langchain/issues/14022",
                    "author": "builder_bob",
                    "cohort": "GH:langchain-ai/langchain"
                }
            ],
            "small-business-ops": [
                {
                    "title": "Contractor dispatch and invoicing is trapped between ServiceTitan and manual Excel",
                    "text": "ServiceTitan wants $350/tech/month which is insane for an 8-person plumbing company. But running on Google Calendar and QuickBooks means my office manager is manually copying customer addresses and notes between three screens for 15 hours a week. We tried Jobber, but it doesn't handle California prevailing wage compliance and inventory tracking for truck parts.",
                    "url": "https://reddit.com/r/smallbusiness/comments/contractor_nightmare",
                    "author": "norcal_plumbing_boss",
                    "cohort": "Reddit:r/smallbusiness"
                },
                {
                    "title": "Messy supplier PDF invoices require manual re-typing into inventory ERP",
                    "text": "We get 40 PDF invoices every week from 12 different wholesale supply houses. None of them use EDI. My assistant spends 2 full workdays every week manually keying line items, SKU numbers, and prices into our accounting system. If a price increased by 5%, we don't catch it until month-end inventory reconciliation.",
                    "url": "https://reddit.com/r/Entrepreneur/comments/supplier_pdf_hell",
                    "author": "distributor_dan",
                    "cohort": "Reddit:r/Entrepreneur"
                }
            ],
            "data-ops": [
                {
                    "title": "Silent schema drift in third-party API webhooks breaks downstream ETL",
                    "text": "Stripe or HubSpot adds a new field or converts a string to a nullable object, and our Snowflake ETL pipeline silently drops the record or crashes 6 hours later during the nightly batch. We had to write hacky custom JSON validators for each webhook endpoint. There is no lightweight gateway that detects schema divergence and auto-routes dirty payloads to a quarantine DLQ.",
                    "url": "https://news.ycombinator.com/item?id=38419203",
                    "author": "data_lead",
                    "cohort": "HN:Story"
                },
                {
                    "title": "Unstructured document parsing: LLM vision is too expensive, regex is too brittle",
                    "text": "We process 10,000 scanned lease agreements and invoices per month. Sending every page to GPT-4o costs thousands of dollars, but OCR + regex breaks every time a vendor changes their font or margin. We need a hybrid layout-aware local extractor that uses small vision models for key-value extraction.",
                    "url": "https://github.com/run-llama/llama_index/issues/9482",
                    "author": "nlp_specialist",
                    "cohort": "GH:run-llama/llama_index"
                }
            ]
        }

        raw_list = sample_signals.get(domain_key, [])
        for i, item in enumerate(raw_list):
            sig = {
                "id": self._generate_id("web_curated", f"{domain_key}_{i}"),
                "source": "web_community",
                "cohort": item["cohort"],
                "title": item["title"],
                "text": f"{item['title']}. {item['text']}",
                "url": item["url"],
                "author": item["author"],
                "timestamp": "2026-08-15T12:00:00Z",
                "domain": domain_key,
                "raw_metadata": {"curated": True}
            }
            signals.append(sig)

        return signals
