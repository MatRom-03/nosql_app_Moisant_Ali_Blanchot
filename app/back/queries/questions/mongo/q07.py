from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q07(BaseQuery):
    question_id = "q07"
    question = "Q7 - Directors with more than 5 films"

    def run(self, context) -> QueryResponse:
        pipeline = [{"$group": {"_id": "$Director", "count": {"$sum": 1}}}, {"$match": {"count": {"$gt": 5}}}, {"$sort": {"count": -1}}]
        return QueryResponse(list(context.db["films"].aggregate(pipeline)))
