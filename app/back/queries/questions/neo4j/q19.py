from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q19(BaseQuery):
    question_id = "q19"
    question = "Q19 - Films with my costars"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (me:Actor {name: $name})-[:A_JOUE]->(f1:Film)<-[:A_JOUE]-(costar:Actor)
            MATCH (costar)-[:A_JOUE]->(f2:Film)
            WHERE f2 <> f1
            RETURN DISTINCT f2.title AS film, costar.name AS acteur_commun
            ORDER BY film
        """,
            name=context.params.get("name", ""),
        )
        return QueryResponse([(row["film"], row["acteur_commun"]) for row in rows])
