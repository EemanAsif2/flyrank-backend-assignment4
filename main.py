from fastapi import FastAPI, status
from pydantic import BaseModel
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


class AuthRequest(BaseModel):
    email: str
    password: str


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


@app.post("/auth/signup", status_code=status.HTTP_201_CREATED)
def signup(data: AuthRequest):
    if not data.email or not data.password:
        return {
            "error": "Email and password are required"
        }

    response = supabase.auth.sign_up({
        "email": data.email,
        "password": data.password,
    })

    if response.user is None:
        return {
            "error": "Signup failed"
        }

    return {
        "user": response.user.model_dump()
    }


@app.post("/auth/login")
def login(data: AuthRequest):
    if not data.email or not data.password:
        return {
            "error": "Email and password are required"
        }

    try:
        response = supabase.auth.sign_in_with_password({
            "email": data.email,
            "password": data.password,
        })
    except Exception:
        return {
            "error": "Invalid login credentials"
        }

    if response.session is None:
        return {
            "error": "Invalid login credentials"
        }

    return {
        "access_token": response.session.access_token,
        "refresh_token": response.session.refresh_token,
    }
