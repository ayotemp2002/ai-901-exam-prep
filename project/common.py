"""Shared helper: build one OpenAI-compatible client from .env (AI-901 concept: client -> endpoint -> model)."""
import os, sys
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

def get_client():
    key = os.getenv("API_KEY")
    if not key or key.startswith("paste-"):
        sys.exit("Missing API_KEY. Copy .env.example to .env and add your key (see docs/02-api-key-setup.md).")
    base = os.getenv("BASE_URL") or None
    return OpenAI(api_key=key, base_url=base)

def model_name():
    return os.getenv("MODEL", "gemini-flash-latest")
