from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q20(BaseQuery):
    question_id = "q20"
    question = "Q20 - Director with most distinct actors"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (d:Realisateur)-[:A_REALISE]->(f:Film)<-[:A_JOUE]-(a:Actor)
            RETURN d.name AS realisateur, count(DISTINCT a) AS nb_acteurs
            ORDER BY nb_acteurs DESC LIMIT 10
        """,
        )
        return QueryResponse([(row["realisateur"], row["nb_acteurs"]) for row in rows])
