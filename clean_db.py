from database import holdings_collection

result = holdings_collection.delete_many({})

print(f"Deleted {result.deleted_count} documents")