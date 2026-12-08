from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PolicyStatement(SdkBaseModel):
    statement: str
    """The body of the AgentCore Cedar or Dogwood policy statement. Contains the policy logic, which can be a Cedar
    policy, a temporal policy, or a guardrails definition."""


class PolicyStatementDict(TypedDict):
    statement: str
