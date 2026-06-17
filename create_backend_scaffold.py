import os

backend_dir = "v:/AURA/backend"

directories = [
    "core",
    "api",
    "api/routes",
    "services",
    "models"
]

for d in directories:
    os.makedirs(os.path.join(backend_dir, d), exist_ok=True)

# Create main.py
main_py = """from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import api_router

app = FastAPI(
    title="AURA-X API",
    description="Backend API for the AURA-X AI Operating System",
    version="1.0.0"
)

# CORS setup for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "AURA-X Systems Nominal"}
"""
with open(os.path.join(backend_dir, "main.py"), "w", encoding="utf-8") as f:
    f.write(main_py)

# Create api/routes/__init__.py
api_router_py = """from fastapi import APIRouter

api_router = APIRouter()

# Placeholder for future routes
# from . import assistant, research, academic, etc.
# api_router.include_router(assistant.router, prefix="/assistant", tags=["assistant"])
"""
with open(os.path.join(backend_dir, "api", "routes", "__init__.py"), "w", encoding="utf-8") as f:
    f.write(api_router_py)

# Create core/config.py
config_py = """import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # Neo4j
    NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
    NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "password")

    # Postgres
    POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "password")
    POSTGRES_SERVER = os.getenv("POSTGRES_SERVER", "localhost")
    POSTGRES_DB = os.getenv("POSTGRES_DB", "aurax")
    SQLALCHEMY_DATABASE_URI = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_SERVER}/{POSTGRES_DB}"

    # ChromaDB
    CHROMA_HOST = os.getenv("CHROMA_HOST", "localhost")
    CHROMA_PORT = os.getenv("CHROMA_PORT", "8000")

settings = Settings()
"""
with open(os.path.join(backend_dir, "core", "config.py"), "w", encoding="utf-8") as f:
    f.write(config_py)

# Create core/db_neo4j.py
db_neo4j_py = """from neo4j import GraphDatabase
from core.config import settings

class Neo4jConnection:
    def __init__(self):
        self.driver = None

    def connect(self):
        try:
            self.driver = GraphDatabase.driver(
                settings.NEO4J_URI, 
                auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
            )
            print("Connected to Neo4j")
        except Exception as e:
            print(f"Failed to connect to Neo4j: {e}")

    def close(self):
        if self.driver is not None:
            self.driver.close()

neo4j_db = Neo4jConnection()
"""
with open(os.path.join(backend_dir, "core", "db_neo4j.py"), "w", encoding="utf-8") as f:
    f.write(db_neo4j_py)

print("Backend scaffolding complete.")
