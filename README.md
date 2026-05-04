# Shakti API

Shakti API is an async FastAPI service for analyzing and simulating "energy" across situations, events, and directed graphs.

## Features

- `POST /shakti/understand` - structured energy analysis for a situation.
- `POST /shakti/think` - deeper chain-style energy reasoning.
- `POST /shakti/ask` - synchronous consciousness Q/A.
- `POST /shakti/know` - register events into MongoDB.
- `POST /shakti/move` - DAG-driven energy movement simulation.
- API key authentication with admin bootstrap endpoint.
- Scope-based authorization (`shakti:invoke` scope required for `/shakti/*`).
- Local Ollama integration (default model: `gemma3`).
- MongoDB persistence.
- Dev and prod Docker environments.

## Quickstart (Local)

1. Copy env:
   - `cp .env.example .env`
2. Bootstrap:
   - `make bootstrap`
3. Run API:
   - `make run`

Open docs at: [http://localhost:8000/docs](http://localhost:8000/docs)

## Docker

- Dev (hot reload): `make dev-up`
- Prod-like: `make up`
- Stop: `make down` or `make dev-down`

After startup, pull model if needed:
- `make pull-gemma`

## Authentication

1. Create API user (admin key required):
   - `POST /admin/users`
   - Header: `X-Admin-Key: <ADMIN_BOOTSTRAP_KEY>`
   - Optional request body `scopes` (default: `["shakti:invoke"]`)
2. Use API key for Shakti endpoints:
   - Header: `X-API-Key: <generated_key>`
3. List API users:
   - `GET /admin/users`
   - Header: `X-Admin-Key: <ADMIN_BOOTSTRAP_KEY>`

## Helper Script

- Seed an API user quickly:
  - `make seed-user` (expects `ADMIN_BOOTSTRAP_KEY` in shell env)
  - or directly: `python3 scripts/seed_api_user.py --admin-key <key> --name <name> --email <email>`

## Example `Situation` TypeScript Interface

See `app/types/situation.ts`.

## Tests

- Run integration tests:
  - `make test`

Tests run in-memory dependencies (no live Mongo/Ollama required).
