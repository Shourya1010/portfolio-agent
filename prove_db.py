# prove_db.py

from database import holdings_collection

print("Count:", holdings_collection.count_documents({}))