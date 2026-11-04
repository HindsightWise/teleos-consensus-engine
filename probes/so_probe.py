"""
StackOverflow / StackExchange Probe for TELEOS
Queries StackExchange's public API for technical bottlenecks, configuration pain, and recurring workarounds.
"""

from typing import List, Dict, Any
import urllib.parse
import html
import re

try:
    from probes.base_probe import BaseProbe, logger
    from config import DOMAINS
except (ImportError, ValueError):
    from .base_probe import BaseProbe, logger
    from ..config import DOMAINS

class StackOverflowProbe(BaseProbe):
    def __init__(self):
        super().__init__(name="stackoverflow", rate_limit_delay=1.0)
        self.base_url = "https://api.stackexchange.com/2.3/search/advanced"

    def _clean_text(self, raw_html: str) -> str:
        if not raw_html:
            return ""
        text = html.unescape(raw_html)
        text = re.sub(r"<[^>]+>", " ", text)
        return " ".join(text.split()).strip()

    def fetch_signals(self, domain_key: str, limit: int = 25) -> List[Dict[str, Any]]:
        domain = DOMAINS.get(domain_key)
        if not domain:
            logger.error(f"Unknown domain: {domain_key}")
            return []

        signals = []
        seen_ids = set()

        pain_queries = [f"{domain_key} workaround", f"{domain_key} alternative"]
        for pq in pain_queries:
            if len(signals) >= limit:
                break

            params = {
                "order": "desc",
                "sort": "votes",
                "q": pq,
                "site": "stackoverflow",
                "pagesize": 15,
                "filter": "withbody"
            }
            query_str = urllib.parse.urlencode(params)
            url = f"{self.base_url}?{query_str}"

            headers = {
                "User-Agent": "TeleosConsensusEngine/1.0",
                "Accept-Encoding": "gzip"
            }
            data = self.fetch_url_json(url, headers=headers)
            if not data or "items" not in data:
                continue

            for item in data["items"]:
                q_id = str(item.get("question_id"))
                if q_id in seen_ids:
                    continue
                seen_ids.add(q_id)

                title = self._clean_text(item.get("title", ""))
                body = self._clean_text(item.get("body", ""))
                combined = f"{title}. {body[:800]}".strip()

                if len(combined) < 40:
                    continue

                sig = {
                    "id": self._generate_id("so_question", q_id),
                    "source": "stackoverflow",
                    "cohort": "SO:Developer",
                    "title": title,
                    "text": combined,
                    "url": item.get("link", f"https://stackoverflow.com/q/{q_id}"),
                    "author": item.get("owner", {}).get("display_name", "anonymous"),
                    "timestamp": str(item.get("creation_date", "")),
                    "domain": domain_key,
                    "raw_metadata": {
                        "score": item.get("score", 0),
                        "answer_count": item.get("answer_count", 0),
                        "view_count": item.get("view_count", 0),
                        "tags": item.get("tags", [])
                    }
                }
                signals.append(sig)

        logger.info(f"StackOverflow probe retrieved {len(signals)} signals for domain '{domain_key}'")
        return signals
