# FlyRank Backend Engineering Assignment — A4

## Auth Login & Protect

Authentication API built with FastAPI and Supabase Auth.

## Features

- User signup with Supabase Auth
- User login with access and refresh tokens
- Public API endpoint
- Protected API endpoints using Bearer authentication
- Token verification with Supabase
- Reusable FastAPI authentication dependency
- Logout endpoint
- Swagger UI with Bearer Token authorization

## Requirements

- Python 3.9+
- FastAPI
- Uvicorn
- Supabase
- python-dotenv

## Environment Variables

Create a `.env` file:

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_key