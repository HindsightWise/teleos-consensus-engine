"""
Semantic Consensus & Multi-Cohort Clustering Engine for TELEOS
Triangulates independent signals into unified Problem Clusters using hybrid TF-IDF and Topic Entanglement.
"""

import math
from typing import List, Dict, Any, Set, Tuple
from collections import defaultdict, Counter
from .text_processor import TextProcessor

# Core Topic Signatures for Cross-Cohort Entanglement
TOPIC_ONTOLOGY = {
    "local_dev_containers": ["docker", "compose", "container", "local", "environment", "microservice", "port", "build"],
    "ci_test_flakiness": ["ci", "github actions", "flaky", "test", "cypress", "playwright", "e2e", "timeout", "retry"],
    "llm_eval_drift": ["rag", "llm", "prompt", "hallucination", "eval", "drift", "schema", "openai", "embeddings"],
    "agent_reliability": ["agent", "langchain", "crewai", "autogen", "recursive", "token", "budget", "deadlock"],
    "contractor_invoicing": ["contractor", "invoice", "servicetitan", "jobber", "quickbooks", "dispatch", "plumbing", "hvac"],
    "document_parsing": ["pdf", "ocr", "unstructured", "extract", "invoice", "table", "layout", "scan"],
    "pipeline_schema_drift": ["schema", "drift", "etl", "snowflake", "webhook", "stripe", "pipeline", "postgres", "sync"]
}

class ConsensusClusterer:
    def __init__(self, similarity_threshold: float = 0.10):
        self.similarity_threshold = similarity_threshold
        self.processor = TextProcessor()

    def _build_tfidf(self, tokenized_docs: List[List[str]]) -> Tuple[List[Dict[str, float]], Dict[str, float]]:
        doc_count = len(tokenized_docs)
        if doc_count == 0:
            return [], {}

        df = defaultdict(int)
        for doc in tokenized_docs:
            for token in set(doc):
                df[token] += 1

        idf = {}
        for token, count in df.items():
            idf[token] = math.log((1.0 + doc_count) / (1.0 + count)) + 1.0

        tfidf_vectors = []
        for doc in tokenized_docs:
            tf = Counter(doc)
            total = len(doc) if len(doc) > 0 else 1
            vec = {}
            for token, count in tf.items():
                vec[token] = (count / total) * idf[token]
            norm = math.sqrt(sum(v * v for v in vec.values()))
            if norm > 0:
                vec = {k: v / norm for k, v in vec.items()}
            tfidf_vectors.append(vec)

        return tfidf_vectors, idf

    def _cosine_similarity(self, vec1: Dict[str, float], vec2: Dict[str, float]) -> float:
        intersection = set(vec1.keys()) & set(vec2.keys())
        return sum(vec1[k] * vec2[k] for k in intersection)

    def _extract_topics(self, text: str) -> Set[str]:
        lower = text.lower()
        matched_topics = set()
        for topic_key, keywords in TOPIC_ONTOLOGY.items():
            overlap = sum(1 for kw in keywords if kw in lower)
            if overlap >= 2:
                matched_topics.add(topic_key)
        return matched_topics

    def cluster_signals(self, signals: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        if not signals:
            return []

        tokenized_docs = []
        signal_topics = []
        for sig in signals:
            combined = sig["title"] + " " + sig["text"]
            tokens = self.processor.tokenize(combined)
            bigrams = self.processor.extract_ngrams(tokens, n=2)
            tokenized_docs.append(tokens + bigrams)
            signal_topics.append(self._extract_topics(combined))

        vectors, idf = self._build_tfidf(tokenized_docs)

        n = len(signals)
        adj = defaultdict(set)
        for i in range(n):
            adj[i].add(i)
            for j in range(i + 1, n):
                # Check domain match first
                if signals[i]["domain"] != signals[j]["domain"]:
                    continue

                # Convergence condition: Cosine similarity >= threshold OR shared specific topic ontology
                cos_sim = self._cosine_similarity(vectors[i], vectors[j])
                topic_overlap = signal_topics[i] & signal_topics[j]

                if cos_sim >= self.similarity_threshold or len(topic_overlap) > 0:
                    adj[i].add(j)
                    adj[j].add(i)

        # Extract Connected Components
        visited = set()
        components = []
        for i in range(n):
            if i not in visited:
                comp = []
                queue = [i]
                visited.add(i)
                while queue:
                    curr = queue.pop(0)
                    comp.append(curr)
                    for neighbor in adj[curr]:
                        if neighbor not in visited:
                            visited.add(neighbor)
                            queue.append(neighbor)
                components.append(comp)

        clusters = []
        for comp_idx, member_indices in enumerate(components):
            member_signals = [signals[idx] for idx in member_indices]
            
            sources = set(s["source"] for s in member_signals)
            cohorts = set(s["cohort"] for s in member_signals)
            cohort_count = len(cohorts)

            # Consensus Index Calculation (The Seismograph Triangulation Standard)
            # 3+ cohorts = High Harmonic Consensus (80 - 100)
            # 2 cohorts = Moderate Consensus (65 - 80)
            # 1 cohort = Single-Source Signal (30 - 50)
            if cohort_count >= 3:
                consensus_score = min(100.0, 82.0 + (cohort_count * 3.0) + len(member_signals))
            elif cohort_count == 2:
                consensus_score = min(82.0, 65.0 + len(member_signals) * 2.0)
            else:
                consensus_score = min(50.0, 30.0 + len(member_signals) * 2.5)

            avg_friction = sum(s.get("pain_score", 0.0) for s in member_signals) / len(member_signals)
            avg_economic = sum(s.get("economic_score", 0.0) for s in member_signals) / len(member_signals)
            avg_workaround = sum(s.get("workaround_score", 0.0) for s in member_signals) / len(member_signals)

            cluster_tokens = []
            for idx in member_indices:
                cluster_tokens.extend(tokenized_docs[idx])
            top_terms = [word for word, _ in Counter(cluster_tokens).most_common(6) if "_" not in word]

            cluster_id = f"cluster_{comp_idx+1}_{signals[member_indices[0]]['domain']}"
            
            clusters.append({
                "id": cluster_id,
                "cluster_id": cluster_id,
                "domain": signals[member_indices[0]]["domain"],
                "member_signals": member_signals,
                "cohort_count": cohort_count,
                "cohorts": list(cohorts),
                "sources": list(sources),
                "signal_count": len(member_signals),
                "consensus_score": round(consensus_score, 1),
                "friction_score": round(avg_friction, 1),
                "economic_score": round(avg_economic, 1),
                "workaround_score": round(avg_workaround, 1),
                "top_terms": top_terms
            })

        return clusters
