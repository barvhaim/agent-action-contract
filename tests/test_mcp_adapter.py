from __future__ import annotations

import json
from pathlib import Path

import pytest

from agent_action_contract.adapters import adapt_mcp_tool


def test_adapt_public_mcp_tool_keeps_safety_fields_missing() -> None:
    fixture = json.loads(
        (Path(__file__).parents[1] / "examples" / "mcp-tool-definition.json").read_text()
    )

    draft = adapt_mcp_tool(fixture)

    assert draft.contract == {
        "version": "1",
        "id": "repository_search",
        "description": "Search public repository metadata",
        "capability": "repository_search",
    }
    assert draft.input_schema == fixture["inputSchema"]
    assert draft.missing_fields == (
        "actor",
        "delegation",
        "effect",
        "resources",
        "risk",
        "approval",
        "recovery",
        "notification",
        "cost",
        "evidence",
    )


def test_adapter_copies_input_schema() -> None:
    schema = {"type": "object", "properties": {"query": {"type": "string"}}}
    draft = adapt_mcp_tool({"name": "search", "inputSchema": schema})

    draft.input_schema["properties"] = {}

    assert schema["properties"] == {"query": {"type": "string"}}


@pytest.mark.parametrize(
    "tool, message",
    [
        ({"inputSchema": {}}, "non-empty string 'name'"),
        ({"name": "search"}, "object 'inputSchema'"),
        ({"name": "search", "description": 42, "inputSchema": {}}, "must be a string"),
    ],
)
def test_adapter_rejects_malformed_tool_definitions(tool: dict[str, object], message: str) -> None:
    with pytest.raises(ValueError, match=message):
        adapt_mcp_tool(tool)
