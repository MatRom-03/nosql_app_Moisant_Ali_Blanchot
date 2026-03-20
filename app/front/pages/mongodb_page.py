"""MongoDB section (Q1-Q13)."""

from __future__ import annotations

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from app.back.database import get_mongo_db
from app.back.queries.service import execute, get_questions

matplotlib.use("Agg")


def render_mongodb_page() -> None:
    st.title("MongoDB - Q1 to Q13")
    db = get_mongo_db()
    if db is None:
        st.error("MongoDB connection failed")
        st.stop()

    options = get_questions("mongo")
    question_id = st.selectbox(
        "Question",
        [qid for qid, _ in options],
        format_func=lambda qid: dict(options)[qid],
    )

    if question_id == "q01":
        res = execute("q01", db=db)
        st.metric("Best year", res.get("_id"), f"{res.get('count')} films")
        data = execute("q04", db=db)
        df = pd.DataFrame(data).rename(columns={"_id": "Year", "count": "Films"}).sort_values("Year")
        fig, ax = plt.subplots(figsize=(12, 4))
        colors = ["#d96f32" if year == res.get("_id") else "#2a7f8f" for year in df["Year"]]
        ax.bar(df["Year"].astype(str), df["Films"], color=colors)
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        st.pyplot(fig)

    elif question_id == "q02":
        count = execute("q02", db=db)
        total = db["films"].count_documents({})
        st.metric("Films after 1999", count, f"out of {total}")

    elif question_id == "q03":
        avg = execute("q03", db=db)
        st.metric("Average votes", f"{float(avg):,.0f}" if avg else "N/A")

    elif question_id == "q04":
        data = execute("q04", db=db)
        df = pd.DataFrame(data).rename(columns={"_id": "Year", "count": "Films"}).sort_values("Year")
        fig, ax = plt.subplots(figsize=(12, 5))
        ax.bar(df["Year"].astype(str), df["Films"], color="#2a7f8f")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        st.pyplot(fig)
        st.dataframe(df, use_container_width=True)

    elif question_id == "q05":
        genres = execute("q05", db=db)
        st.write(f"{len(genres)} genres found")
        st.dataframe(pd.DataFrame({"Genre": genres}), use_container_width=True)

    elif question_id == "q06":
        film = execute("q06", db=db)
        if film:
            st.success(f"Top revenue: {film.get('title')} ({film.get('year')})")
            col1, col2, col3 = st.columns(3)
            col1.metric("Revenue", f"${float(film.get('Revenue (Millions)') or 0):.1f}M")
            col2.metric("Votes", f"{int(film.get('Votes') or 0):,}")
            col3.metric("Metascore", film.get("Metascore", "N/A"))

    elif question_id == "q07":
        data = execute("q07", db=db)
        if data:
            st.dataframe(pd.DataFrame(data).rename(columns={"_id": "Director", "count": "Films"}), use_container_width=True)
        else:
            st.info("No director with more than 5 films")

    elif question_id == "q08":
        data = execute("q08", db=db)
        df = pd.DataFrame(data).rename(columns={"_id": "Genre", "avgRevenue": "Avg revenue (M$)", "count": "Films"})
        st.metric("Top genre", df.iloc[0]["Genre"], f"${df.iloc[0]['Avg revenue (M$)']:.1f}M")
        st.dataframe(df, use_container_width=True)

    elif question_id == "q09":
        data = execute("q09", db=db)
        for decade, films in data.items():
            with st.expander(decade):
                for index, film in enumerate(films, start=1):
                    st.write(f"{index}. {film.get('title')} (Metascore: {film.get('Metascore')})")

    elif question_id == "q10":
        st.dataframe(pd.DataFrame(execute("q10", db=db)), use_container_width=True)

    elif question_id == "q11":
        rows = execute("q11", db=db)
        df = pd.DataFrame(rows, columns=["Title", "Year", "Metascore", "Revenue (M$)"])
        st.dataframe(df, use_container_width=True)

    elif question_id == "q12":
        fig, corr, pvalue = execute("q12", db=db)
        c1, c2 = st.columns(2)
        c1.metric("Pearson r", f"{corr:.4f}")
        c2.metric("p-value", f"{pvalue:.4f}")
        st.pyplot(fig)

    elif question_id == "q13":
        data = execute("q13", db=db)
        df = pd.DataFrame(data).rename(columns={"_id": "Decade", "avgRuntime": "Average runtime", "count": "Films"})
        st.dataframe(df, use_container_width=True)
