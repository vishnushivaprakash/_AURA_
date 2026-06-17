import chromadb
from chromadb.config import Settings
from core.config import settings

class ChromaDBConnection:
    def __init__(self):
        self.client = None

    def connect(self):
        try:
            self.client = chromadb.HttpClient(
                host=settings.CHROMA_HOST, 
                port=settings.CHROMA_PORT
            )
            print("Connected to ChromaDB")
        except Exception as e:
            print(f"Failed to connect to ChromaDB: {e}")

    def get_collection(self, name: str):
        if not self.client:
            self.connect()
        return self.client.get_or_create_collection(name=name)

chroma_db = ChromaDBConnection()
