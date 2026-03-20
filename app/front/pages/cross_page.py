"""Cross-db section (Q27-Q30)."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from app.back.database import get_mongo_db, get_neo4j_driver
from app.back.queries.service import execute, get_questions


def render_cross_page() -> None:
    st.title("Cross analysis - Q27 to Q30")
    db = get_mongo_db()
    driver = get_neo4j_driver()

    options = get_questions("cross")
    question_id = st.selectbox(
        "Question",
        [qid for qid, _ in options],
        format_func=lambda qid: dict(options)[qid],
    )

    if question_id == "q27":
        if db is None:
            st.error("MongoDB connection failed")
            return
        data = execute("q27", db=db)
        st.dataframe(pd.DataFrame(data), use_container_width=True)

    elif question_id == "q28":
        if driver is None:
            st.error("Neo4j connection failed")
            return
        actor = st.text_input("Actor", "Matt Damon")
        if st.button("Recommend"):
            data = execute("q28", driver=driver, actor=actor)
            st.dataframe(pd.DataFrame(data, columns=["Film", "Genre", "Metascore"]), use_container_width=True)

    elif question_id == "q29":
        if driver is None:
            st.error("Neo4j connection failed")
            return
        if st.button("Create competition relations"):
            count = execute("q29", driver=driver)
            st.success(f"{count} relations created")

    elif question_id == "q30":
        if driver is None:
            st.error("Neo4j connection failed")
            return
        data = execute("q30", driver=driver)
        columns = ["Director", "Actor", "Films", "Average revenue", "Average metascore"]
        st.dataframe(pd.DataFrame(data, columns=columns), use_container_width=True)
