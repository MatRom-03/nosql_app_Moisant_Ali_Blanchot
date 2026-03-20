from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q16(BaseQuery):
    question_id = "q16"
    question = "Q16 - Actor with highest total revenue"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (a:Actor)-[:A_JOUE]->(f:Film)
            WHERE f.Revenue IS NOT NULL
            RETURN a.name AS acteur, round(sum(toFloat(f.Revenue)), 2) AS total_revenue
            ORDER BY total_revenue DESC LIMIT 10
        """,
        )
        return QueryResponse([(row["acteur"], row["total_revenue"]) for row in rows])
