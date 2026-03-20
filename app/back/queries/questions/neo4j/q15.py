from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q15(BaseQuery):
    question_id = "q15"
    question = "Q15 - Actors who played with Anne Hathaway"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (anne:Actor {name: "Anne Hathaway"})-[:A_JOUE]->(f:Film)<-[:A_JOUE]-(other:Actor)
            WHERE other.name <> "Anne Hathaway"
            RETURN DISTINCT other.name AS acteur ORDER BY acteur
        """,
        )
        return QueryResponse([(row["acteur"],) for row in rows])
