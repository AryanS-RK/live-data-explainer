"""Shared Gemini helpers for AI Builders Weeks 10-14."""
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / '.env')


def get_client():
    key = os.getenv('GEMINI_API_KEY') or os.getenv('GOOGLE_API_KEY')
    if not key:
        raise RuntimeError('Missing GEMINI_API_KEY. Copy .env.example to .env and paste your own key.')
    return genai.Client(api_key=key)


def get_model():
    return os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')
