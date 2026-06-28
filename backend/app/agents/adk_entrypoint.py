"""
Entry point for ADK local runtimes such as `adk web`.
"""

from app.agents.registry import root_agent

__all__ = ["root_agent"]
