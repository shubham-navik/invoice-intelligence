# AI Invoice Intelligence

FastAPI foundation for invoice processing, with PostgreSQL/pgvector and Redis
provided through Docker Compose.

## Local development

1. Copy `.env.example` to `.env` and set a private local `POSTGRES_PASSWORD` and
	`SECRET_KEY`. Keep `.env` out of version control.
2. Create and activate a virtual environment, then install dependencies:

	```sh
	python -m venv venv
	source venv/bin/activate
	pip install -r requirment.txt
	```

3. Start the database and Redis:

	```sh
	docker compose up -d
	```

4. Run the API:

	```sh
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
	```

`GET /health` checks both PostgreSQL and Redis and returns `503` if either is
unavailable. The PostgreSQL image includes pgvector, and the initialization
script enables the `vector` extension for a new database volume.

## Production configuration

Set `APP_ENV=production`, `DEBUG=False`, and provide a unique `SECRET_KEY` of at
least 32 characters along with production database, Redis, and AI credentials
through the deployment environment or secret manager. Do not use the example
values in production.