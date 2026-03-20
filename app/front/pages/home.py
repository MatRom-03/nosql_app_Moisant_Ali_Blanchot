"""Home page rendering."""

from __future__ import annotations

import streamlit as st

from app.back.database import get_mongo_db, get_neo4j_driver
from app.utils.ui import info_card


def render_home() -> None:
    st.title("NoSQL Explorer")
    st.caption("MongoDB + Neo4j - ESIEA project")

    st.markdown(
        """
        This app covers 30 analysis questions split across:
        - MongoDB analytics
        - Neo4j graph exploration
        - Cross-database scenarios
        """
    )

    col1, col2 = st.columns(2)
    with col1:
        db = get_mongo_db()
        if db is not None:
            count = db["films"].count_documents({})
            info_card("MongoDB", f"{count} films", "Connection OK")
        else:
            st.error("MongoDB connection failed")

    with col2:
        driver = get_neo4j_driver()
        if driver is not None:
            info_card("Neo4j", "Graph ready", "Connection OK")
        else:
            st.error("Neo4j connection failed")
