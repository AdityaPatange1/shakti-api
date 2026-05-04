# Architecture

## Overview

Shakti API follows a layered architecture with strict separation of concerns:

- **Routers layer**: request/response mapping and HTTP contracts.
- **Service layer**: orchestration, domain logic, async workflows.
- **Repository layer**: data persistence abstractions.
- **Infrastructure layer**: MongoDB and Ollama clients.
- **Security layer**: API key and admin bootstrap guards.

This supports SOLID-style modularity and testability.

## Request Flow

1. Request enters FastAPI router.
2. API key dependency validates consumer (for `/shakti/*`).
3. Router delegates to `ShaktiService`.
4. Service:
   - Calls Ollama client for language reasoning endpoints.
   - Calls repository for event persistence.
   - Uses DAG + numeric operations for energy movement simulation.
5. Response is returned as JSON.

## Async Strategy

- All I/O is async (`httpx`, `motor`, FastAPI handlers).
- `/shakti/move` uses `asyncio.gather` and semaphore-based throttling for stream simulation parallelism.

## Mathematical Structures

- **Sets**: node uniqueness (`set(nodes)`).
- **Graph theory**: DAG constraints and path guarantees (`networkx`).
- **Functions/mutators**: service methods transform request state to response state.
- **Vectorized arrays**: random energy distribution matrix (`numpy`).
- **Logic**: validation constraints for graph consistency and path existence.

## Security

- Admin bootstrap key (`X-Admin-Key`) protects user registration endpoint.
- API key (`X-API-Key`) required for all `/shakti/*` endpoints.
- Keys are generated with secure random token generation.

## Environments

- **Dev**: `docker-compose.dev.yml` with hot reload and bind mounts.
- **Prod**: `docker-compose.yml` static process, detached mode usage.

## Components

- `app/main.py` app factory and lifecycle.
- `app/routers/*` endpoint contracts.
- `app/services/shakti_service.py` use-case orchestration.
- `app/db/repositories.py` repository interfaces and implementations.
- `app/services/ollama_client.py` model integration.
- `tests/*` automated integration coverage with in-memory doubles.
