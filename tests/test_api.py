import pytest


@pytest.mark.asyncio
async def test_health(client):
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_admin_and_shakti_flow(client):
    create_user_response = await client.post(
        "/admin/users",
        headers={"X-Admin-Key": "test-admin-key"},
        json={"name": "Test User", "email": "test@example.com"},
    )
    assert create_user_response.status_code == 201
    api_key = create_user_response.json()["api_key"]

    understand_payload = {
        "situation": {
            "situation_id": "s1",
            "context": "Career transition",
            "emotional_tone": "uncertain",
            "constraints": ["time", "money"],
            "entities": ["self", "mentor"],
            "metadata": {"urgency": "high"},
        },
        "prompt": "What energy pattern is active?",
        "person": "Asha",
        "place": "Bengaluru",
        "additional_parameters": {"season": "spring"},
    }
    understand_response = await client.post(
        "/shakti/understand",
        headers={"X-API-Key": api_key},
        json=understand_payload,
    )
    assert understand_response.status_code == 200
    assert "analysis" in understand_response.json()

    move_payload = {
        "source": "root",
        "destination": "target",
        "nodes": ["root", "mid", "target"],
        "edges": [["root", "mid"], ["mid", "target"]],
        "stream_size": 10,
        "max_parallel_streams": 2,
    }
    move_response = await client.post("/shakti/move", headers={"X-API-Key": api_key}, json=move_payload)
    assert move_response.status_code == 200
    assert move_response.json()["destination"] == "target"

    list_users_response = await client.get("/admin/users", headers={"X-Admin-Key": "test-admin-key"})
    assert list_users_response.status_code == 200
    users = list_users_response.json()
    assert len(users) == 1
    assert users[0]["email"] == "test@example.com"
    assert users[0]["scopes"] == ["shakti:invoke"]


@pytest.mark.asyncio
async def test_scope_enforcement(client):
    create_user_response = await client.post(
        "/admin/users",
        headers={"X-Admin-Key": "test-admin-key"},
        json={
            "name": "Limited User",
            "email": "limited@example.com",
            "scopes": ["shakti:read"],
        },
    )
    assert create_user_response.status_code == 201
    api_key = create_user_response.json()["api_key"]

    understand_payload = {
        "situation": {
            "situation_id": "s2",
            "context": "Relationship tension",
            "emotional_tone": "sensitive",
            "constraints": [],
            "entities": ["A", "B"],
            "metadata": {},
        },
        "prompt": "Analyze energy",
        "person": "User",
        "place": "Home",
        "additional_parameters": {},
    }
    response = await client.post(
        "/shakti/understand",
        headers={"X-API-Key": api_key},
        json=understand_payload,
    )
    assert response.status_code == 403
