.PHONY: bootstrap run test lint up down dev-up dev-down pull-gemma seed-user

bootstrap:
	bash scripts/bootstrap.sh

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest -q

up:
	docker compose up --build -d

down:
	docker compose down

dev-up:
	docker compose -f docker-compose.dev.yml up --build

dev-down:
	docker compose -f docker-compose.dev.yml down

pull-gemma:
	docker compose exec ollama ollama pull gemma3

seed-user:
	python3 scripts/seed_api_user.py --base-url http://localhost:8000 --admin-key $$ADMIN_BOOTSTRAP_KEY --name "Dev User" --email dev@example.com
