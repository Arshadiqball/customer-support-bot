"""Support answers that stay on the FAQ."""
from __future__ import annotations
import re

def words(text: str) -> set[str]:
    return {word for word in re.findall(r"[a-z0-9]+", text.lower()) if len(word) > 2}

class Desk:
    def __init__(self) -> None:
        self.articles: dict[str, str] = {}
    def add(self, article_id: str, body: str) -> None:
        if not article_id.strip() or len(words(body)) < 2:
            raise ValueError("article id and body required")
        if article_id in self.articles:
            raise ValueError("duplicate article")
        self.articles[article_id] = body.strip()
    def answer(self, question: str) -> dict:
        query = words(question)
        if not query:
            raise ValueError("question required")
        best = None
        for article_id, body in self.articles.items():
            score = len(query & words(body))
            if best is None or score > best[0]:
                best = (score, article_id, body)
        if best is None or best[0] < 2:
            return {"answer": "I will hand this to a person.", "source": None}
        return {"answer": best[2], "source": best[1]}

def main() -> None:
    desk = Desk()
    desk.add("a1", "Refunds take five business days.")
    print(desk.answer("How many days do refunds take?"))

if __name__ == "__main__":
    main()
