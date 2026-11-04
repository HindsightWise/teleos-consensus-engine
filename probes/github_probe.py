"""
GitHub Issues & Discussions Probe for TELEOS
Queries GitHub's public API to identify unresolved engineering friction and chronic bugs.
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

class GitHubProbe(BaseProbe):
    def __init__(self):
        super().__init__(name="github_issues", rate_limit_delay=1.2)
        self.base_url = "https://api.github.com/search/issues"

    def _clean_markdown(self, raw_md: str) -> str:
        if not raw_md:
            return ""
        text = re.sub(r"```.*?```", " ", raw_md, flags=re.DOTALL)
        text = re.sub(r"`[^`]+`", " ", text)
        text = re.sub(r"!\[.*?\]\(.*?\)", " ", text)
        text = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", text)
        text = re.sub(r"^#+\s*", "", text, flags=re.MULTILINE)
        text = re.sub(r"^>\s*", "", text, flags=re.MULTILINE)
        return " ".join(text.split()).strip()

    def fetch_signals(self, domain_key: str, limit: int = 30) -> List[Dict[str, Any]]:
        domain = DOMAINS.get(domain_key)
        if not domain:
            logger.error(f"Unknown domain: {domain_key}")
            return []

        signals = []
        seen_ids = set()

        search_terms = domain.github_topics[:3]
        for term in search_terms:
            if len(signals) >= limit:
                break

            query = f"{term} \"workaround\" state:open is:issue comments:>2"
            encoded_query = urllib.parse.quote_plus(query)
            url = f"{self.base_url}?q={encoded_query}&sort=reactions&order=desc&per_page=15"
            
            headers = {
                "User-Agent": "TeleosConsensusEngine/1.0",
                "Accept": "application/vnd.github.v3+json"
            }
            data = self.fetch_url_json(url, headers=headers)
            if not data or "items" not in data:
                continue

            for item in data["items"]:
                issue_id = str(item.get("id"))
                if issue_id in seen_ids:
                    continue
                seen_ids.add(issue_id)

                title = item.get("title", "")
                raw_body = item.get("body") or ""
                clean_body = self._clean_markdown(raw_body)
                combined = f"{title}. {clean_body[:800]}".strip()

                if len(combined) < 30:
                    continue

                html_url = item.get("html_url", "")
                repo_match = re.search(r"github\.com/([^/]+/[^/]+)", html_url)
                repo_name = repo_match.group(1) if repo_match else "github"

                sig = {
                    "id": self._generate_id("gh_issue", issue_id),
                    "source": "github",
                    "cohort": f"GH:{repo_name}",
                    "title": title,
                    "text": combined,
                    "url": html_url,
                    "author": item.get("user", {}).get("login", "anonymous"),
                    "timestamp": item.get("created_at", ""),
                    "domain": domain_key,
                    "raw_metadata": {
                        "comments": item.get("comments", 0),
                        "reactions": item.get("reactions", {}).get("total_count", 0),
                        "state": item.get("state", "open")
                    }
                }
                signals.append(sig)

        logger.info(f"GitHub probe retrieved {len(signals)} signals for domain '{domain_key}'")
        return signals
