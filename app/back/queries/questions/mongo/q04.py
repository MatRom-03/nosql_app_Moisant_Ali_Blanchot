from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q04(BaseQuery):
    question_id = "q04"
    question = "Q4 - Films per year"

    def run(self, context) -> QueryResponse:
        pipeline = [{"$group": {"_id": "$year", "count": {"$sum": 1}}}, {"$sort": {"_id": 1}}]
        return QueryResponse(list(context.db["films"].aggregate(pipeline)))
