from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q29(BaseQuery):
    question_id = "q29"
    question = "Q29 - Create competition relations"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (d1:Realisateur)-[:A_REALISE]->(f1:Film)-[:APPARTIENT_A]->(g:Genre)
                      <-[:APPARTIENT_A]-(f2:Film)<-[:A_REALISE]-(d2:Realisateur)
            WHERE d1 <> d2 AND f1.year = f2.year
            WITH d1, d2, f1.year AS annee, count(DISTINCT g) AS genres_communs
            WHERE genres_communs >= 1
            MERGE (d1)-[r:CONCURRENCE {annee: annee, genres_communs: genres_communs}]->(d2)
            RETURN count(r) AS nb_relations
        """,
        )
        return QueryResponse(rows[0]["nb_relations"] if rows else 0)
