#!/bin/bash
set -e

echo "Waiting for MongoDB..."
until python3 -c "from pymongo import MongoClient; MongoClient('$MONGO_URI', serverSelectionTimeoutMS=3000).server_info()" 2>/dev/null; do
  sleep 3
done
echo "MongoDB ready"

echo "Waiting for Neo4j..."
until python3 -c "from neo4j import GraphDatabase; d=GraphDatabase.driver('$NEO4J_URI', auth=('$NEO4J_USER','$NEO4J_PASSWORD')); d.verify_connectivity(); d.close()" 2>/dev/null; do
  sleep 5
done
echo "Neo4j ready"

echo "Checking MongoDB dataset..."
python3 - << 'PYEOF'
import json
import os
from pymongo import MongoClient

client = MongoClient(os.environ["MONGO_URI"])
db = client[os.getenv("MONGO_DB_NAME", "entertainment")]
col = db["films"]

if col.count_documents({}) == 0:
    print("Importing movies.json into MongoDB...")
    with open("/workspace/movies.json", encoding="utf-8") as handle:
        docs = [json.loads(line) for line in handle if line.strip()]
    col.insert_many(docs)
    print(f"Inserted {len(docs)} films")
else:
    print(f"MongoDB already populated: {col.count_documents({})} films")
PYEOF

echo "Checking Neo4j graph..."
python3 - << 'PYEOF'
import os
import subprocess
from neo4j import GraphDatabase

driver = GraphDatabase.driver(
    os.environ["NEO4J_URI"],
    auth=(os.environ["NEO4J_USER"], os.environ["NEO4J_PASSWORD"]),
)

with driver.session() as session:
    count = session.run("MATCH (n) RETURN count(n) AS c").single()["c"]

if count == 0:
    print("Importing data into Neo4j...")
    subprocess.run(["python3", "-m", "app.back.services.import_to_neo4j"], check=True)
else:
    print(f"Neo4j already populated: {count} nodes")

driver.close()
PYEOF

echo "Starting Streamlit..."
exec streamlit run streamlit_app.py \
  --server.address=0.0.0.0 \
  --server.port=8501 \
  --server.headless=true \
  --browser.gatherUsageStats=false
