from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q08(BaseQuery):
    question_id = "q08"
    question = "Q8 - Genre with highest average revenue"

    def run(self, context) -> QueryResponse:
        pipeline = [
            {"$match": {"Revenue (Millions)": {"$type": ["double", "int", "long", "decimal"], "$gt": 0}}},
            {"$project": {"genres": {"$split": ["$genre", ","]}, "Revenue (Millions)": 1}},
            {"$unwind": "$genres"},
            {"$group": {"_id": {"$trim": {"input": "$genres"}}, "avgRevenue": {"$avg": "$Revenue (Millions)"}, "count": {"$sum": 1}}},
            {"$sort": {"avgRevenue": -1}},
        ]
        return QueryResponse(list(context.db["films"].aggregate(pipeline)))
