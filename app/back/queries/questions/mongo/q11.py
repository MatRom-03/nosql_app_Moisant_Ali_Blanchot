from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q11(BaseQuery):
    question_id = "q11"
    question = "Q11 - Metascore > 80 and Revenue > 50M"

    def run(self, context) -> QueryResponse:
        rows = list(
            context.db["films"]
            .find(
                {"Metascore": {"$gt": 80}, "Revenue (Millions)": {"$gt": 50}},
                {"_id": 0, "title": 1, "year": 1, "Metascore": 1, "Revenue (Millions)": 1},
            )
            .sort("Metascore", -1)
        )
        return QueryResponse([[row.get("title"), row.get("year"), row.get("Metascore"), row.get("Revenue (Millions)")] for row in rows])
