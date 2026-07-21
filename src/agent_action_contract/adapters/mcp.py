"""Deterministic conversion of an MCP tool definition into an incomplete draft."""

from __future__ import annotations

from collections.abc import Mapping
from copy import deepcopy
from dataclasses import dataclass

_SAFETY_FIELDS = (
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


@dataclass(frozen=True)
class MCPToolDraft:
    """Mapped MCP metadata plus safety fields a caller still has to supply."""

    contract: dict[str, object]
    input_schema: dict[str, object]
    missing_fields: tuple[str, ...]


def adapt_mcp_tool(tool: Mapping[str, object]) -> MCPToolDraft:
    """Map public MCP metadata without guessing authorization or safety policy."""

    name = tool.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("MCP tool definition must contain a non-empty string 'name'")

    input_schema = tool.get("inputSchema")
    if not isinstance(input_schema, dict):
        raise ValueError("MCP tool definition must contain an object 'inputSchema'")

    description = tool.get("description")
    if description is not None and not isinstance(description, str):
        raise ValueError("MCP tool 'description' must be a string when provided")

    normalized_name = name.strip()
    contract: dict[str, object] = {
        "version": "1",
        "id": normalized_name,
        "description": description.strip() if description else f"Invoke MCP tool {normalized_name}",
        "capability": normalized_name,
    }
    return MCPToolDraft(
        contract=contract,
        input_schema=deepcopy(input_schema),
        missing_fields=_SAFETY_FIELDS,
    )
