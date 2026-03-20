from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q05(BaseQuery):
    question_id = "q05"
    question = "Q5 - Distinct genres"

    def run(self, context) -> QueryResponse:
        pipeline = [
            {"$project": {"genres": {"$split": ["$genre", ","]}}},
            {"$unwind": "$genres"},
            {"$group": {"_id": {"$trim": {"input": "$genres"}}}},
        ]
        rows = list(context.db["films"].aggregate(pipeline))
        return QueryResponse(sorted([row["_id"] for row in rows if row["_id"]]))
