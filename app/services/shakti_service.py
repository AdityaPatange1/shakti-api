import asyncio
import random
from typing import Any

import networkx as nx
import numpy as np

from app.db.repositories import EventRepositoryProtocol
from app.models.api import AskRequest, KnowRequest, MoveRequest, ThinkRequest, UnderstandRequest


class ShaktiService:
    def __init__(self, event_repository: EventRepositoryProtocol, ollama_client: Any) -> None:
        self._event_repository = event_repository
        self._ollama_client = ollama_client

    async def understand(self, request: UnderstandRequest) -> dict[str, Any]:
        prompt = (
            "Analyze this situation from an energy perspective.\n"
            f"Person: {request.person}\n"
            f"Place: {request.place}\n"
            f"Situation: {request.situation.model_dump_json()}\n"
            f"Additional: {request.additional_parameters}\n"
            f"Focus: {request.prompt}"
        )
        analysis = await self._ollama_client.generate(prompt=prompt, system="You are an energy analyst.")
        return {"analysis": analysis, "situation_id": request.situation.situation_id}

    async def think(self, request: ThinkRequest) -> dict[str, Any]:
        prompt = (
            "Think step-by-step with internal structure and return concise output.\n"
            f"Depth: {request.thinking_depth}\n"
            f"Situation: {request.situation.model_dump_json()}\n"
            f"Prompt: {request.prompt}"
        )
        response = await self._ollama_client.generate(prompt=prompt, system="You are a strategic energy thinker.")
        return {"thought": response, "depth": request.thinking_depth}

    async def ask(self, request: AskRequest) -> dict[str, Any]:
        prompt = f"Consciousness: {request.consciousness}\nQuestion: {request.question}\nContext: {request.context}"
        answer = await self._ollama_client.generate(prompt=prompt, system="Answer directly and clearly.")
        return {"answer": answer, "consciousness": request.consciousness}

    async def know(self, request: KnowRequest) -> dict[str, Any]:
        event = await self._event_repository.create_event(
            event_type=request.event_type,
            payload=request.payload,
            tags=request.tags,
        )
        return {"event_id": event["_id"], "registered": True, "created_at": event["created_at"]}

    async def move(self, request: MoveRequest) -> dict[str, Any]:
        graph = nx.DiGraph()
        all_nodes = set(request.nodes) | {request.source, request.destination}
        graph.add_nodes_from(all_nodes)
        graph.add_edges_from(request.edges)

        if not nx.is_directed_acyclic_graph(graph):
            raise ValueError("Provided graph is not a DAG")

        if not nx.has_path(graph, request.source, request.destination):
            raise ValueError("No path between source and destination")

        topological_order = list(nx.topological_sort(graph))
        transfer_matrix = np.random.rand(len(topological_order), request.stream_size)
        normalized = transfer_matrix / np.maximum(transfer_matrix.sum(axis=1, keepdims=True), 1e-9)

        semaphore = asyncio.Semaphore(request.max_parallel_streams)

        async def emit_stream(node_index: int, node_name: str) -> dict[str, Any]:
            async with semaphore:
                await asyncio.sleep(0.005)
                stream_values = normalized[node_index].tolist()
                return {
                    "node": node_name,
                    "energy_mass": float(sum(stream_values)),
                    "stream_values": stream_values[:5],
                }

        tasks = [emit_stream(index, node) for index, node in enumerate(topological_order)]
        stream_results = await asyncio.gather(*tasks)

        return {
            "source": request.source,
            "destination": request.destination,
            "topological_order": topological_order,
            "streams": stream_results,
        }
