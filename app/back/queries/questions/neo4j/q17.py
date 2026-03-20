from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q17(BaseQuery):
    question_id = "q17"
    question = "Q17 - Average votes"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (f:Film) WHERE f.Votes IS NOT NULL
            RETURN round(avg(toFloat(f.Votes)), 0) AS avg_votes
        """,
        )
        return QueryResponse(rows[0]["avg_votes"] if rows else None)
