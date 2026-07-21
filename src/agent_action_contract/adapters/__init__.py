"""Adapters for translating external tool descriptions into contract drafts."""

from agent_action_contract.adapters.mcp import MCPToolDraft, adapt_mcp_tool

__all__ = ["MCPToolDraft", "adapt_mcp_tool"]
