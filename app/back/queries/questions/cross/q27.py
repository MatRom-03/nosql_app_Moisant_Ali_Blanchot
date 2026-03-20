from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q27(BaseQuery):
    question_id = "q27"
    question = "Q27 - Shared genre, different directors"

    def run(self, context) -> QueryResponse:
        pipeline = [
            {"$match": {"genre": {"$exists": True}, "Director": {"$exists": True}}},
            {"$project": {"title": 1, "Director": 1, "genres": {"$split": ["$genre", ","]}}},
            {"$unwind": "$genres"},
            {"$group": {"_id": {"$trim": {"input": "$genres"}}, "films": {"$addToSet": {"title": "$title", "director": "$Director"}}}},
            {"$match": {"films.1": {"$exists": True}}},
            {"$sort": {"_id": 1}},
        ]
        rows = list(context.db["films"].aggregate(pipeline))
        result = []
        for row in rows:
            directors = {film["director"] for film in row["films"]}
            if len(directors) > 1:
                for film in row["films"][:4]:
                    result.append({"Genre": row["_id"], "Film": film["title"], "Director": film["director"]})
        return QueryResponse(result)
