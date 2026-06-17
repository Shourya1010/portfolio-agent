from database import client, db
from database import db
from database import db

print(db.command("ping"))

print(db.list_collection_names())
print("Database Name:", db.name)
print("Databases:", client.list_database_names())