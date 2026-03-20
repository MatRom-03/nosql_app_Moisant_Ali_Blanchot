from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q25(BaseQuery):
    question_id = "q25"
    question = "Q25 - Shortest path between two actors"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH path = shortestPath((a1:Actor {name: $actor1})-[*]-(a2:Actor {name: $actor2}))
            RETURN [n IN nodes(path) | coalesce(n.name, n.title)] AS chemin, length(path) AS longueur
        """,
            actor1=context.params.get("actor1", ""),
            actor2=context.params.get("actor2", ""),
        )
        if rows:
            return QueryResponse((rows[0]["chemin"], rows[0]["longueur"]))
        return QueryResponse((None, None))
