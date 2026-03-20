from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q23(BaseQuery):
    question_id = "q23"
    question = "Q23 - Recommend film for actor"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (a:Actor {name: $name})-[:A_JOUE]->(f:Film)-[:APPARTIENT_A]->(g:Genre)
            WITH a, collect(DISTINCT g.name) AS genres_joues
            MATCH (f2:Film)-[:APPARTIENT_A]->(g2:Genre)
            WHERE g2.name IN genres_joues
              AND NOT EXISTS { (a)-[:A_JOUE]->(f2) }
            RETURN DISTINCT f2.title AS film, g2.name AS genre, f2.Metascore AS score
            ORDER BY score DESC LIMIT 10
        """,
            name=context.params.get("actor", ""),
        )
        return QueryResponse([(row["film"], row["genre"], row["score"]) for row in rows])
