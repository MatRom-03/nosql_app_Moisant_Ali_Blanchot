from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q21(BaseQuery):
    question_id = "q21"
    question = "Q21 - Most connected films"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (f1:Film)<-[:A_JOUE]-(a:Actor)-[:A_JOUE]->(f2:Film)
            WHERE f1 <> f2
            RETURN f1.title AS film, count(DISTINCT a) AS acteurs_communs
            ORDER BY acteurs_communs DESC LIMIT 10
        """,
        )
        return QueryResponse([(row["film"], row["acteurs_communs"]) for row in rows])
