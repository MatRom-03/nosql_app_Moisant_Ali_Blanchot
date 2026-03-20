from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j.q23 import Q23


class Q28(BaseQuery):
    question_id = "q28"
    question = "Q28 - Film recommendation by actor"

    def run(self, context) -> QueryResponse:
        return Q23().run(context)
