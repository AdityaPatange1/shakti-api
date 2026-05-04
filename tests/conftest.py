import os

import pytest
from httpx import ASGITransport, AsyncClient

os.environ["ADMIN_BOOTSTRAP_KEY"] = "test-admin-key"

from app.main import create_app


@pytest.fixture
async def client() -> AsyncClient:
    app = create_app(testing=True)
    async with app.router.lifespan_context(app):
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://testserver") as async_client:
            yield async_client
