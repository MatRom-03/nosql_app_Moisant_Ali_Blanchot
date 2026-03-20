from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q24(BaseQuery):
    question_id = "q24"
    question = "Q24 - Create INFLUENCE_PAR relations"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (d1:Realisateur)-[:A_REALISE]->(f1:Film)-[:APPARTIENT_A]->(g:Genre)
                      <-[:APPARTIENT_A]-(f2:Film)<-[:A_REALISE]-(d2:Realisateur)
            WHERE d1 <> d2
            WITH d1, d2, count(DISTINCT g) AS genres_communs
            WHERE genres_communs >= 2
            MERGE (d1)-[r:INFLUENCE_PAR {genres_communs: genres_communs}]->(d2)
            RETURN count(r) AS nb_relations
        """,
        )
        return QueryResponse(rows[0]["nb_relations"] if rows else 0)
