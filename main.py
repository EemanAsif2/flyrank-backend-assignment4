from fastapi import FastAPI
from dotenv import load_dotenv
from supabase import create_client, Client
import os

load_dotenv()

app = FastAPI(
    title="FlyRank Auth API",
    description="Authentication API using FastAPI and Supabase.",
    version="4.0.0",
)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)


@app.get("/")
def root():
    return {
        "message": "FlyRank Auth API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
