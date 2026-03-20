from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q03(BaseQuery):
    question_id = "q03"
    question = "Q3 - Average votes in 2007"

    def run(self, context) -> QueryResponse:
        pipeline = [{"$match": {"year": 2007}}, {"$group": {"_id": None, "avgVotes": {"$avg": "$Votes"}}}]
        result = list(context.db["films"].aggregate(pipeline))
        return QueryResponse(result[0]["avgVotes"] if result else None)
