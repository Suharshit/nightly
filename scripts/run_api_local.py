"""Run the API on :8000 against the local Docker Postgres (DATABASE_URL_LOCAL from .env).

The plain `uvicorn api.app.main:app` uses DATABASE_URL, which is Supabase (live data).
"""
import os
import sys

import uvicorn
from dotenv import load_dotenv

load_dotenv()
local = os.environ.get("DATABASE_URL_LOCAL")
if not local:
    sys.exit("DATABASE_URL_LOCAL is not set in .env")
os.environ["DATABASE_URL"] = local  # set before the app loads; load_dotenv will not override it

sys.path.insert(0, os.getcwd())
uvicorn.run("api.app.main:app", port=8000)
