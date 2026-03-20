from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q06(BaseQuery):
    question_id = "q06"
    question = "Q6 - Highest revenue film"

    def run(self, context) -> QueryResponse:
        film = context.db["films"].find_one(
            {"Revenue (Millions)": {"$type": ["double", "int", "long", "decimal"]}},
            sort=[("Revenue (Millions)", -1)],
        )
        return QueryResponse(film)
