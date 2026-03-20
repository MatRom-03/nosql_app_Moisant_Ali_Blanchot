from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q13(BaseQuery):
    question_id = "q13"
    question = "Q13 - Average runtime per decade"

    def run(self, context) -> QueryResponse:
        pipeline = [
            {"$match": {"Runtime (Minutes)": {"$exists": True, "$gt": 0}}},
            {"$addFields": {"decade": {"$subtract": ["$year", {"$mod": ["$year", 10]}]}}},
            {"$group": {"_id": "$decade", "avgRuntime": {"$avg": "$Runtime (Minutes)"}, "count": {"$sum": 1}}},
            {"$sort": {"_id": 1}},
        ]
        return QueryResponse(list(context.db["films"].aggregate(pipeline)))
