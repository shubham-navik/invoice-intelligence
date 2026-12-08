import pypandoc

content = """# AI Invoice Intelligence — Python dependencies
# Install with: pip install -r requirements.txt
#
# Note: This file contains Python packages only. PostgreSQL, Redis, Docker,
# and the Tesseract OCR executable must be installed/run separately.

# -------------------------
# API and application setup
# -------------------------

fastapi>=0.115.0
# FastAPI: builds the REST API, handles routes, request validation, and responses.

uvicorn[standard]>=0.30.0
# Uvicorn: ASGI server used to run the FastAPI application locally and in production.

python-multipart>=0.0.9
# Parses multipart/form-data requests, required when uploading PDF invoice files.

pydantic>=2.8.0
# Defines and validates structured data, including fields extracted from invoices.

pydantic-settings>=2.4.0
# Loads application configuration and secrets from environment variables/.env files.

# -------------------------
# Database and migrations
# -------------------------

sqlalchemy[asyncio]>=2.0.30
# SQLAlchemy: database ORM; the asyncio extra supports async database operations.

asyncpg>=0.29.0
# PostgreSQL async driver used by SQLAlchemy to communicate with PostgreSQL.

alembic>=1.13.0
# Manages database schema migrations as models and tables evolve.

pgvector>=0.3.0
# Python integration for PostgreSQL's pgvector extension; useful later for semantic search.

# -------------------------
# PDF and OCR processing
# -------------------------

pymupdf>=1.24.0
# Extracts text and metadata from text-based PDFs; also helps inspect PDF pages.

pillow>=10.4.0
# Image processing library used to prepare scanned invoice pages for OCR.

pytesseract>=0.3.10
# Python wrapper that sends images to the Tesseract OCR executable.
# Install the Tesseract system package separately; pip install alone is not enough.

# -------------------------
# AI model integration
# -------------------------

openai>=1.40.0
# OpenAI Python SDK for calling an LLM to extract invoice fields and produce analysis.
# If using Anthropic instead, install the anthropic package and adapt the AI service.

# -------------------------
# Background jobs and caching
# -------------------------

redis>=5.0.0
# Python Redis client; used for queue coordination, caching, and job state.

celery>=5.4.0
# Background task queue for processing large PDFs/OCR/LLM requests outside API requests.

# -------------------------
# HTTP and testing
# -------------------------

httpx>=0.27.0
# HTTP client for calling external services and testing FastAPI endpoints.

pytest>=8.0.0
# Test framework for unit and integration tests.

pytest-asyncio>=0.23.0
# Adds support for testing asynchronous Python functions.

# -------------------------
# Code quality
# -------------------------

ruff>=0.6.0
# Fast Python linter and formatter to keep code consistent and catch common issues.
"""

output_path = "/mnt/data/requirements.txt"
pypandoc.convert_text(content, "plain", format="md", outputfile=output_path, extra_args=["--standalone"])
print(output_path)
