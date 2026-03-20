from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q09(BaseQuery):
    question_id = "q09"
    question = "Q9 - Top 3 films per decade by Metascore"

    def run(self, context) -> QueryResponse:
        pipeline = [
            {"$match": {"Metascore": {"$exists": True, "$ne": None}}},
            {"$addFields": {"decade": {"$subtract": ["$year", {"$mod": ["$year", 10]}]}}},
            {"$sort": {"decade": 1, "Metascore": -1}},
            {"$group": {"_id": "$decade", "films": {"$push": {"title": "$title", "Metascore": "$Metascore"}}}},
            {"$project": {"films": {"$slice": ["$films", 3]}}},
            {"$sort": {"_id": 1}},
        ]
        rows = list(context.db["films"].aggregate(pipeline))
        return QueryResponse({f"{row['_id']}s": row["films"] for row in rows})
