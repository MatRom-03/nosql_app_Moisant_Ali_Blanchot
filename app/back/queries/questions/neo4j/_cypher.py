from __future__ import annotations


def run_query(driver, query, **params):
    with driver.session() as session:
        result = session.run(query, **params)
        return [dict(record) for record in result]
