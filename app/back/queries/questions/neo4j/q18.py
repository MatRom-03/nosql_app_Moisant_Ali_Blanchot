from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q18(BaseQuery):
    question_id = "q18"
    question = "Q18 - Most common genre"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (f:Film)-[:APPARTIENT_A]->(g:Genre)
            RETURN g.name AS genre, count(f) AS nb_films
            ORDER BY nb_films DESC LIMIT 15
        """,
        )
        return QueryResponse([(row["genre"], row["nb_films"]) for row in rows])
