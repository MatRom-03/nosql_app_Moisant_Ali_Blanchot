"""Import data from MongoDB into Neo4j."""

from __future__ import annotations

from app.back.database import get_mongo_db, get_neo4j_driver

PROJECT_MEMBERS = [
    "Matteo Moisant",
    "Mehdi Ali",
    "Romain Blanchot",
]
PROJECT_FILM_TITLE = "The Departed"


def import_data():
    db = get_mongo_db()
    driver = get_neo4j_driver()

    if db is None or driver is None:
        print("Connection failed. Check environment variables.")
        return

    films = list(db["films"].find({}))
    print(f"Found {len(films)} films in MongoDB")

    with driver.session() as session:
        constraints = [
            "CREATE CONSTRAINT IF NOT EXISTS FOR (f:Film) REQUIRE f.id IS UNIQUE",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (a:Actor) REQUIRE a.name IS UNIQUE",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (r:Realisateur) REQUIRE r.name IS UNIQUE",
            "CREATE CONSTRAINT IF NOT EXISTS FOR (g:Genre) REQUIRE g.name IS UNIQUE",
        ]
        for constraint in constraints:
            session.run(constraint)

        for index, film in enumerate(films):
            film_id = str(film.get("_id", index))
            session.run(
                """
                MERGE (f:Film {id: $id})
                SET f.title     = $title,
                    f.year      = $year,
                    f.Votes     = $votes,
                    f.Revenue   = $revenue,
                    f.Metascore = $metascore
            """,
                id=film_id,
                title=film.get("title", ""),
                year=film.get("year"),
                votes=film.get("Votes"),
                revenue=film.get("Revenue (Millions)"),
                metascore=film.get("Metascore"),
            )

            director = (film.get("Director") or "").strip()
            if director:
                session.run(
                    """
                    MERGE (d:Realisateur {name: $director})
                    WITH d MATCH (f:Film {id: $film_id})
                    MERGE (d)-[:A_REALISE]->(f)
                """,
                    director=director,
                    film_id=film_id,
                )

            for actor in [name.strip() for name in (film.get("Actors", "").split(",")) if name.strip()]:
                session.run(
                    """
                    MERGE (a:Actor {name: $actor})
                    WITH a MATCH (f:Film {id: $film_id})
                    MERGE (a)-[:A_JOUE]->(f)
                """,
                    actor=actor,
                    film_id=film_id,
                )

            for genre in [name.strip() for name in (film.get("genre", "").split(",")) if name.strip()]:
                session.run(
                    """
                    MERGE (g:Genre {name: $genre})
                    WITH g MATCH (f:Film {id: $film_id})
                    MERGE (f)-[:APPARTIENT_A]->(g)
                """,
                    genre=genre,
                    film_id=film_id,
                )

        for member in PROJECT_MEMBERS:
            session.run(
                """
                MERGE (a:Actor {name: $name})
                WITH a
                MATCH (f:Film {title: $film_title})
                MERGE (a)-[:A_JOUE]->(f)
            """,
                name=member,
                film_title=PROJECT_FILM_TITLE,
            )

    print("Neo4j import complete")


if __name__ == "__main__":
    import_data()
