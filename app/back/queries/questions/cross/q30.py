from __future__ import annotations

from app.back.queries.base import BaseQuery, QueryResponse
from app.back.queries.questions.neo4j._cypher import run_query


class Q30(BaseQuery):
    question_id = "q30"
    question = "Q30 - Director/actor collaboration analysis"

    def run(self, context) -> QueryResponse:
        rows = run_query(
            context.driver,
            """
            MATCH (d:Realisateur)-[:A_REALISE]->(f:Film)<-[:A_JOUE]-(a:Actor)
            WHERE f.Revenue IS NOT NULL AND f.Metascore IS NOT NULL
            WITH d.name AS realisateur, a.name AS acteur,
                 count(f) AS nb_films,
                 round(avg(toFloat(f.Revenue)), 2) AS revenu_moyen,
                 round(avg(toFloat(f.Metascore)), 1) AS metascore_moyen
            WHERE nb_films >= 2
            RETURN realisateur, acteur, nb_films, revenu_moyen, metascore_moyen
            ORDER BY nb_films DESC, revenu_moyen DESC LIMIT 30
        """,
        )
        return QueryResponse(
            [
                (row["realisateur"], row["acteur"], row["nb_films"], row["revenu_moyen"], row["metascore_moyen"])
                for row in rows
            ]
        )
