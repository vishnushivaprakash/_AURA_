from motor.motor_asyncio import AsyncIOMotorClient
from core.config import settings

class MongoDBConnection:
    def __init__(self):
        self.client = None
        self.db = None

    def connect(self):
        try:
            self.client = AsyncIOMotorClient(settings.MONGO_URI)
            # Use a default database name, e.g., "aurax"
            self.db = self.client.get_database("aurax")
            print("Connected to MongoDB via Motor")
        except Exception as e:
            print(f"Failed to connect to MongoDB: {e}")

    def close(self):
        if self.client is not None:
            self.client.close()
            print("Closed MongoDB connection")

mongo_db = MongoDBConnection()
