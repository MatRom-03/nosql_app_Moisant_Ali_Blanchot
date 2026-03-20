from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q10(BaseQuery):
    question_id = "q10"
    question = "Q10 - Longest film by genre"

    def run(self, context) -> QueryResponse:
        pipeline = [
            {"$match": {"Runtime (Minutes)": {"$exists": True, "$gt": 0}}},
            {"$project": {"title": 1, "Runtime (Minutes)": 1, "genres": {"$split": ["$genre", ","]}}},
            {"$unwind": "$genres"},
            {"$sort": {"Runtime (Minutes)": -1}},
            {"$group": {"_id": {"$trim": {"input": "$genres"}}, "longestRuntime": {"$first": "$Runtime (Minutes)"}, "title": {"$first": "$title"}}},
            {"$sort": {"longestRuntime": -1}},
        ]
        rows = list(context.db["films"].aggregate(pipeline))
        return QueryResponse([{"Genre": row["_id"], "Film": row["title"], "Runtime (min)": row["longestRuntime"]} for row in rows])
