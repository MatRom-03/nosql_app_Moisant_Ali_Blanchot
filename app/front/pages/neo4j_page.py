"""Neo4j section (Q14-Q26)."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from app.back.database import get_neo4j_driver
from app.back.queries.service import execute, get_questions


def render_neo4j_page() -> None:
    st.title("Neo4j - Q14 to Q26")
    driver = get_neo4j_driver()
    if driver is None:
        st.error("Neo4j connection failed")
        st.stop()

    options = get_questions("neo4j")
    question_id = st.selectbox(
        "Question",
        [qid for qid, _ in options],
        format_func=lambda qid: dict(options)[qid],
    )

    if question_id == "q14":
        data = execute("q14", driver=driver)
        df = pd.DataFrame(data, columns=["Actor", "Films"])
        st.dataframe(df, use_container_width=True)

    elif question_id == "q15":
        data = execute("q15", driver=driver)
        st.dataframe(pd.DataFrame(data, columns=["Actor"]), use_container_width=True)

    elif question_id == "q16":
        data = execute("q16", driver=driver)
        st.dataframe(pd.DataFrame(data, columns=["Actor", "Revenue (M$)"]), use_container_width=True)

    elif question_id == "q17":
        avg = execute("q17", driver=driver)
        st.metric("Average votes", f"{float(avg):,.0f}" if avg else "N/A")

    elif question_id == "q18":
        data = execute("q18", driver=driver)
        st.dataframe(pd.DataFrame(data, columns=["Genre", "Films"]), use_container_width=True)

    elif question_id == "q19":
        name = st.text_input("Actor name", "Prenom Nom 1")
        if st.button("Search"):
            data = execute("q19", driver=driver, name=name)
            st.dataframe(pd.DataFrame(data, columns=["Film", "Shared actor"]), use_container_width=True)

    elif question_id == "q20":
        data = execute("q20", driver=driver)
        st.dataframe(pd.DataFrame(data, columns=["Director", "Distinct actors"]), use_container_width=True)

    elif question_id == "q21":
        data = execute("q21", driver=driver)
        st.dataframe(pd.DataFrame(data, columns=["Film", "Shared actors"]), use_container_width=True)

    elif question_id == "q22":
        data = execute("q22", driver=driver)
        st.dataframe(pd.DataFrame(data, columns=["Actor", "Directors"]), use_container_width=True)

    elif question_id == "q23":
        actor = st.text_input("Actor", "Leonardo DiCaprio")
        if st.button("Recommend"):
            data = execute("q23", driver=driver, actor=actor)
            st.dataframe(pd.DataFrame(data, columns=["Film", "Genre", "Metascore"]), use_container_width=True)

    elif question_id == "q24":
        if st.button("Create relations"):
            count = execute("q24", driver=driver)
            st.success(f"{count} relations created")

    elif question_id == "q25":
        c1, c2 = st.columns(2)
        actor1 = c1.text_input("Actor 1", "Tom Hanks")
        actor2 = c2.text_input("Actor 2", "Scarlett Johansson")
        if st.button("Find path"):
            path, length = execute("q25", driver=driver, actor1=actor1, actor2=actor2)
            if path:
                st.metric("Path length", length)
                st.write(" -> ".join(path))
            else:
                st.warning("No path found")

    elif question_id == "q26":
        if st.button("Run Louvain"):
            data = execute("q26", driver=driver)
            if data:
                st.dataframe(pd.DataFrame(data, columns=["Actor", "Community"]), use_container_width=True)
            else:
                st.error("GDS not available or query failed")
