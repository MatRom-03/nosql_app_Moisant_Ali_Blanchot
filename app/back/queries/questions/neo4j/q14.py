from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q14(BaseQuery):
    question_id = "q14"
    question = "Q14 - Actor with most films"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (a:Actor)-[:A_JOUE]->(f:Film)
            RETURN a.name AS acteur, count(f) AS nb_films
            ORDER BY nb_films DESC LIMIT 10
        """,
        )
        return QueryResponse([(row["acteur"], row["nb_films"]) for row in rows])
