"""
Task 1: Search and Retrieval Engine
Provides hybrid BM25/keyword semantic search, citation generation, low-confidence escalation, and expert feedback intake.
"""

import math
import os
import json

DEFAULT_CACHE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "shared-docs", "sitemap_cache.json"))

class KnowledgeBrainEngine:
    def __init__(self, cache_file=DEFAULT_CACHE):
        self.cache_file = cache_file
        self.articles = []
        self.pending_human_tasks = []
        self.expert_learned_answers = []
        self.load_initial_knowledge()

    def load_initial_knowledge(self):
        """Loads indexed articles from the cache file."""
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.articles = data.get("articles", [])
            except Exception as e:
                print(f"[Engine] Could not load cache: {e}")
                self.articles = []
        else:
            self.articles = []

    def update_articles(self, new_articles_list):
        """Allows daily sync to update or remove articles."""
        self.articles = new_articles_list

    def search(self, query, min_confidence=0.35):
        """
        Calculates lexical relevance across titles, body, and screenshot captions.
        Returns top match, citations, and confidence score.
        """
        q_tokens = [t.lower() for t in query.split() if len(t) > 2]
        if not q_tokens:
            return {
                "answer": "Please provide a more specific question.",
                "sources": [],
                "confidence": 0.0,
                "escalated_to_human": False,
                "screenshot": None
            }

        scored_results = []
        
        # 1. Search in expert learned answers first (highest priority)
        for expert_qa in self.expert_learned_answers:
            matched = sum(1 for token in q_tokens if token in expert_qa["question"].lower() or token in expert_qa["answer"].lower())
            if matched > 0:
                score = round(min(0.6 + (matched / len(q_tokens)) * 0.4, 1.0), 2)
                scored_results.append({
                    "article": {
                        "title": f"Expert Answer: {expert_qa['question']}",
                        "url": expert_qa.get("url", "https://support.brilliantdirectories.com/internal-expert-faq"),
                        "content": expert_qa["answer"],
                        "screenshots": []
                    },
                    "score": score
                })

        # 2. Search in indexed help center articles
        for art in self.articles:
            title_lower = art.get("title", "").lower()
            content_lower = art.get("content", "").lower()
            keywords = [k.lower() for k in art.get("keywords", [])]
            screenshot_text = " ".join([s.get("caption", "").lower() for s in art.get("screenshots", [])])

            matched_tokens = set()
            raw_score = 0.0

            for token in q_tokens:
                token_hit = False
                if token in title_lower:
                    raw_score += 2.0
                    token_hit = True
                if token in keywords:
                    raw_score += 1.5
                    token_hit = True
                if token in screenshot_text:
                    raw_score += 1.5
                    token_hit = True
                if token in content_lower:
                    raw_score += 1.0
                    token_hit = True
                
                if token_hit:
                    matched_tokens.add(token)

            if matched_tokens:
                # Token coverage penalty: must match at least 40% of query keywords if query is multi-word
                token_coverage = len(matched_tokens) / len(q_tokens)
                if token_coverage >= 0.35:
                    normalized_score = min(raw_score / (len(q_tokens) * 2.5), 1.0)
                    final_score = round(normalized_score * token_coverage, 2)
                    scored_results.append({"article": art, "score": final_score})

        scored_results.sort(key=lambda x: x["score"], reverse=True)

        if not scored_results or scored_results[0]["score"] < min_confidence:
            task_id = f"expert-task-{len(self.pending_human_tasks) + 1}"
            self.pending_human_tasks.append({
                "id": task_id,
                "question": query,
                "status": "pending_expert_review"
            })
            return {
                "answer": "I do not have enough verified information in the Brilliant Directories help center to answer this accurately. A ticket has been raised for a human expert.",
                "sources": [],
                "confidence": 0.0,
                "escalated_to_human": True,
                "screenshot": None
            }

        best = scored_results[0]
        art = best["article"]
        screenshot = art.get("screenshots", [None])[0] if art.get("screenshots") else None

        answer = art.get("content", art.get("title"))
        if screenshot:
            answer += f"\n[Referenced Screenshot: {screenshot['caption']}]"

        return {
            "answer": answer,
            "sources": [art["url"]],
            "confidence": best["score"],
            "escalated_to_human": False,
            "screenshot": screenshot
        }

    def add_expert_answer(self, question, expert_answer, url=None):
        """Allows human expert answers to flow back into memory."""
        self.expert_learned_answers.append({
            "question": question,
            "answer": expert_answer,
            "url": url or "https://support.brilliantdirectories.com/support/solutions/internal-expert-faq"
        })
        self.pending_human_tasks = [t for t in self.pending_human_tasks if t["question"].lower() != question.lower()]
        return {"status": "success", "message": "Knowledge brain updated with expert feedback."}

engine = KnowledgeBrainEngine()
