from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q26(BaseQuery):
    question_id = "q26"
    question = "Q26 - Actor communities (Louvain)"

    def run(self, context) -> QueryResponse:
        try:
            run_query(
                context.driver,
                """
                CALL gds.graph.project('actorGraph', 'Actor', {A_JOUE: {orientation: 'UNDIRECTED'}})
            """,
            )
            rows = run_query(
                context.driver,
                """
                CALL gds.louvain.stream('actorGraph')
                YIELD nodeId, communityId
                RETURN gds.util.asNode(nodeId).name AS acteur, communityId AS communaute
                ORDER BY communaute LIMIT 50
            """,
            )
            run_query(context.driver, "CALL gds.graph.drop('actorGraph')")
            return QueryResponse([(row["acteur"], row["communaute"]) for row in rows])
        except Exception:
            return QueryResponse([])
