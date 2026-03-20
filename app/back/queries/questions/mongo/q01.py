from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q01(BaseQuery):
    question_id = "q01"
    question = "Q1 - Best year by number of films"

    def run(self, context) -> QueryResponse:
        pipeline = [{"$group": {"_id": "$year", "count": {"$sum": 1}}}, {"$sort": {"count": -1}}, {"$limit": 1}]
        result = list(context.db["films"].aggregate(pipeline))
        return QueryResponse(result[0] if result else {})
