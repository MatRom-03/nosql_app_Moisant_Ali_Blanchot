"""Database connection helpers for MongoDB and Neo4j."""

from __future__ import annotations

import streamlit as st
from neo4j import GraphDatabase
from pymongo import MongoClient

from app.conf.settings import get_settings


@st.cache_resource
def get_mongo_db():
    settings = get_settings()
    try:
        client = MongoClient(settings.mongo_uri, serverSelectionTimeoutMS=5000)
        client.server_info()
        return client[settings.mongo_db_name]
    except Exception as exc:
        print(f"[MongoDB] Connection error: {exc}")
        return None


@st.cache_resource
def get_neo4j_driver():
    settings = get_settings()
    try:
        driver = GraphDatabase.driver(
            settings.neo4j_uri,
            auth=(settings.neo4j_user, settings.neo4j_password),
        )
        driver.verify_connectivity()
        return driver
    except Exception as exc:
        print(f"[Neo4j] Connection error: {exc}")
        return None
