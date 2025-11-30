import os
from dotenv import load_dotenv

load_dotenv()

BACKEND_URL = "https://final-backend-y9ad.onrender.com/"
CORS_ORIGINS = [
    "http://localhost:3000",  # Frontend
    "http://localhost:8080",  # Alternative
    "https://final-backend-y9ad.onrender.com/",  # Backend
]
