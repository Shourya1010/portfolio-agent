from bson import ObjectId
from database import holdings_collection
from models.holding import Holding


class PortfolioService:

    def __init__(self):
        self.collection = holdings_collection

    def add_holding(self, holding: Holding):

        result = self.collection.insert_one(
            holding.model_dump(exclude_none=True)
        )

        return str(result.inserted_id)

    def get_all_holdings(self):

        holdings = list(self.collection.find())

        for holding in holdings:
            holding["_id"] = str(holding["_id"])

        return holdings

    def get_holding_by_id(self, holding_id: str):

        holding = self.collection.find_one(
            {"_id": ObjectId(holding_id)}
        )

        if holding:
            holding["_id"] = str(holding["_id"])

        return holding

    def update_holding(self, holding_id: str, update_data: dict):

        result = self.collection.update_one(
            {"_id": ObjectId(holding_id)},
            {"$set": update_data}
        )

        return result.modified_count

    def delete_holding(self, holding_id: str):

        result = self.collection.delete_one(
            {"_id": ObjectId(holding_id)}
        )

        return result.deleted_count

    def delete_holding_by_symbol(self, symbol: str):

        result = self.collection.delete_one(
            {"symbol": symbol.upper()}
        )

        return result.deleted_count

    def update_quantity(self, symbol: str, quantity: float):

        result = self.collection.update_one(
            {"symbol": symbol.upper()},
            {"$set": {"quantity": quantity}}
        )

        return result.modified_count