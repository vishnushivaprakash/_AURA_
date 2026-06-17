from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import api_router
from core.db_mongo import mongo_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    mongo_db.connect()
    yield
    mongo_db.close()

app = FastAPI(
    title="AURA-X API",
    description="Backend API for the AURA-X AI Operating System",
    version="1.0.0",
    lifespan=lifespan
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
