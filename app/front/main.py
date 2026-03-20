"""Streamlit entrypoint for NoSQL Explorer."""

from __future__ import annotations

import streamlit as st

from app.front.pages.cross_page import render_cross_page
from app.front.pages.home import render_home
from app.front.pages.mongodb_page import render_mongodb_page
from app.front.pages.neo4j_page import render_neo4j_page
from app.utils.ui import apply_theme


def run() -> None:
    st.set_page_config(page_title="NoSQL Explorer", page_icon="db", layout="wide")

    st.sidebar.title("NoSQL Explorer")
    theme_mode = st.sidebar.selectbox("Theme", ["Light", "Dark"], index=0)
    apply_theme(theme_mode or "Light")

    section = st.sidebar.radio(
        "Section",
        [
            "Home",
            "MongoDB (Q1-Q13)",
            "Neo4j (Q14-Q26)",
            "Cross (Q27-Q30)",
        ],
    )

    if section == "Home":
        render_home()
    elif section == "MongoDB (Q1-Q13)":
        render_mongodb_page()
    elif section == "Neo4j (Q14-Q26)":
        render_neo4j_page()
    else:
        render_cross_page()


if __name__ == "__main__":
    run()
