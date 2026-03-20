db = db.getSiblingDB("entertainment");

db.createUser({
  user: "appuser",
  pwd: "apppass123",
  roles: [{ role: "readWrite", db: "entertainment" }],
});

db.createCollection("films");
print("Initialized entertainment database and films collection.");
