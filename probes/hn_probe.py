"""
Hacker News Probe for TELEOS
Queries the Algolia HN Search API for Ask HN, stories, and comments indicating structural friction.
"""

from typing import List, Dict, Any
import urllib.parse
import re
import html

try:
    from probes.base_probe import BaseProbe, logger
    from config import DOMAINS, PAIN_SIGNATURES
except (ImportError, ValueError):
    from .base_probe import BaseProbe, logger
    from ..config import DOMAINS, PAIN_SIGNATURES

class HNProbe(BaseProbe):
    def __init__(self):
        super().__init__(name="hacker_news", rate_limit_delay=0.6)
        self.base_url = "https://hn.algolia.com/api/v1"

    def _clean_text(self, raw_html: str) -> str:
        if not raw_html:
            return ""
        text = html.unescape(raw_html)
        text = re.sub(r"<[^>]+>", " ", text)
        return " ".join(text.split()).strip()

    def fetch_signals(self, domain_key: str, limit: int = 30) -> List[Dict[str, Any]]:
        domain = DOMAINS.get(domain_key)
        if not domain:
            logger.error(f"Unknown domain: {domain_key}")
            return []

        signals = []
        seen_ids = set()

        queries = domain.hn_keywords[:3]
        for query in queries:
            if len(signals) >= limit:
                break
            encoded_query = urllib.parse.quote_plus(query)
            url = f"{self.base_url}/search?query={encoded_query}&tags=story&hitsPerPage=15"
            data = self.fetch_url_json(url)
            if not data or "hits" not in data:
                continue

            for hit in data["hits"]:
                object_id = str(hit.get("objectID"))
                if object_id in seen_ids:
                    continue
                seen_ids.add(object_id)

                title = hit.get("title", "")
                story_text = hit.get("story_text") or ""
                clean_body = self._clean_text(story_text)
                combined_text = f"{title}. {clean_body}".strip()

                if len(combined_text) < 30:
                    continue

                sig = {
                    "id": self._generate_id("hn_story", object_id),
                    "source": "hacker_news",
                    "cohort": "HN:Story",
                    "title": title,
                    "text": combined_text,
                    "url": f"https://news.ycombinator.com/item?id={object_id}",
                    "author": hit.get("author", "anonymous"),
                    "timestamp": hit.get("created_at", ""),
                    "domain": domain_key,
                    "raw_metadata": {
                        "points": hit.get("points", 0),
                        "num_comments": hit.get("num_comments", 0),
                        "hn_id": object_id
                    }
                }
                signals.append(sig)

        pain_phrases = ["waste hours", "manual workaround", "pricing ridiculous", "broken sync"]
        for phrase in pain_phrases:
            if len(signals) >= limit:
                break
            combined_query = f"{domain_key} {phrase}"
            encoded_query = urllib.parse.quote_plus(combined_query)
            url = f"{self.base_url}/search_by_date?query={encoded_query}&tags=comment&hitsPerPage=10"
            data = self.fetch_url_json(url)
            if not data or "hits" not in data:
                continue

            for hit in data["hits"]:
                object_id = str(hit.get("objectID"))
                if object_id in seen_ids:
                    continue
                seen_ids.add(object_id)

                comment_text = self._clean_text(hit.get("comment_text", ""))
                if len(comment_text) < 40:
                    continue

                story_title = hit.get("story_title") or "HN Comment"
                sig = {
                    "id": self._generate_id("hn_comment", object_id),
                    "source": "hacker_news",
                    "cohort": "HN:Comment",
                    "title": f"Comment on: {story_title}",
                    "text": comment_text,
                    "url": f"https://news.ycombinator.com/item?id={object_id}",
                    "author": hit.get("author", "anonymous"),
                    "timestamp": hit.get("created_at", ""),
                    "domain": domain_key,
                    "raw_metadata": {
                        "story_id": hit.get("story_id"),
                        "hn_id": object_id
                    }
                }
                signals.append(sig)

        logger.info(f"HN probe retrieved {len(signals)} signals for domain '{domain_key}'")
        return signals
