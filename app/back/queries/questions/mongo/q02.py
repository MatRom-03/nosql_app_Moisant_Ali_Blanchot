from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse


class Q02(BaseQuery):
    question_id = "q02"
    question = "Q2 - Number of films after 1999"

    def run(self, context) -> QueryResponse:
        return QueryResponse(context.db["films"].count_documents({"year": {"$gt": 1999}}))
