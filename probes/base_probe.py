"""
Base Probe Abstract Class for TELEOS
Defines common interface, rate limiting, and signal normalization.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
import hashlib
import time
import urllib.request
import json
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("teleos.probe")

class BaseProbe(ABC):
    def __init__(self, name: str, rate_limit_delay: float = 1.0):
        self.name = name
        self.rate_limit_delay = rate_limit_delay
        self.last_call_time = 0.0

    def _rate_limit(self):
        elapsed = time.time() - self.last_call_time
        if elapsed < self.rate_limit_delay:
            time.sleep(self.rate_limit_delay - elapsed)
        self.last_call_time = time.time()

    def _generate_id(self, source: str, unique_key: str) -> str:
        h = hashlib.sha256(f"{source}:{unique_key}".encode("utf-8")).hexdigest()[:16]
        return f"{source}_{h}"

    def fetch_url_json(self, url: str, headers: Dict[str, str] = None, timeout: int = 12) -> Any:
        self._rate_limit()
        default_headers = {
            "User-Agent": "TeleosConsensusEngine/1.0 (Research; macOS)",
            "Accept": "application/json"
        }
        if headers:
            default_headers.update(headers)
        
        req = urllib.request.Request(url, headers=default_headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as response:
                raw_bytes = response.read()
                # Handle possible gzip compression
                if response.info().get("Content-Encoding") == "gzip":
                    import gzip
                    raw_bytes = gzip.decompress(raw_bytes)
                return json.loads(raw_bytes.decode("utf-8", errors="ignore"))
        except Exception as e:
            logger.warning(f"Failed to fetch {url} on probe {self.name}: {e}")
            return None

    @abstractmethod
    def fetch_signals(self, domain_key: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Fetch signals from the external cohort source for a given domain."""
        pass
