"""UI helper functions for Streamlit views."""

from __future__ import annotations

from pathlib import Path

import streamlit as st


def apply_theme(mode: str = "Light") -> None:
    filename = "theme-dark.css" if mode == "Dark" else "theme-light.css"
    css_path = Path(__file__).resolve().parents[1] / "front" / "styles" / filename
    css = css_path.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def info_card(title: str, value: str, subtitle: str = "") -> None:
    st.markdown(
        f"""
        <div class="info-card">
            <p class="info-label">{title}</p>
            <p class="info-value">{value}</p>
            <p class="info-sub">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
