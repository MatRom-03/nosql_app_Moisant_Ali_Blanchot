from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q22(BaseQuery):
    question_id = "q22"
    question = "Q22 - Top actors by number of directors"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (a:Actor)-[:A_JOUE]->(f:Film)<-[:A_REALISE]-(d:Realisateur)
            RETURN a.name AS acteur, count(DISTINCT d) AS nb_realisateurs
            ORDER BY nb_realisateurs DESC LIMIT 5
        """,
        )
        return QueryResponse([(row["acteur"], row["nb_realisateurs"]) for row in rows])
