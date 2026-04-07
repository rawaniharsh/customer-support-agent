"""
Application configuration and settings.
"""
import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).resolve().parent.parent.parent
BACKEND_DIR = BASE_DIR / "backend"
COMPANY_DOCS_DIR = BASE_DIR / "company_docs"
LOGS_DIR = BACKEND_DIR / "logs"

# Create logs directory if it doesn't exist
LOGS_DIR.mkdir(exist_ok=True)

# API Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_DEBUG = os.getenv("API_DEBUG", "True") == "True"

# LLM Configuration
LLM_MODEL = os.getenv("LLM_MODEL", "llama2")  # Options: llama2, mistral, mixtral, phi
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "http://localhost:11434")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", 0.7))
LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", 2048))

# Embedding Configuration
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "BAAI/bge-small-en")
EMBEDDING_DEVICE = os.getenv("EMBEDDING_DEVICE", "cpu")

# Vector Database Configuration
VECTOR_DB_TYPE = os.getenv("VECTOR_DB_TYPE", "chroma")  # Options: chroma, qdrant
VECTOR_DB_PATH = BACKEND_DIR / "data" / "vector_db"
VECTOR_DB_PERSIST = os.getenv("VECTOR_DB_PERSIST", "True") == "True"

# RAG Configuration
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 200))
TOP_K_RETRIEVAL = int(os.getenv("TOP_K_RETRIEVAL", 5))
SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", 0.3))

# Memory Configuration
CONVERSATION_MEMORY_TYPE = os.getenv("CONVERSATION_MEMORY_TYPE", "buffer")  # Options: buffer, summary
MAX_MEMORY_MESSAGES = int(os.getenv("MAX_MEMORY_MESSAGES", 10))

# Confidence Threshold
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", 0.6))

# Support Queue Configuration
MAX_ESCALATION_QUEUE_SIZE = int(os.getenv("MAX_ESCALATION_QUEUE_SIZE", 100))

# Logging Configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = LOGS_DIR / "app.log"

# CORS Configuration
CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",")

# Features
ENABLE_CONVERSATION_MEMORY = os.getenv("ENABLE_CONVERSATION_MEMORY", "True") == "True"
ENABLE_CONFIDENCE_EVALUATION = os.getenv("ENABLE_CONFIDENCE_EVALUATION", "True") == "True"
ENABLE_AUTO_ESCALATION = os.getenv("ENABLE_AUTO_ESCALATION", "True") == "True"

print(f"✓ Configuration loaded:")
print(f"  - Base Directory: {BASE_DIR}")
print(f"  - Company Docs: {COMPANY_DOCS_DIR}")
print(f"  - Vector DB: {VECTOR_DB_PATH}")
print(f"  - LLM Model: {LLM_MODEL}")
print(f"  - Embedding Model: {EMBEDDING_MODEL}")
