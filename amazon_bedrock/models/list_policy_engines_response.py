from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_engine import PolicyEngine, PolicyEngineDict


class ListPolicyEnginesResponse(SdkBaseModel):
    policy_engines: list[PolicyEngine] = Field(alias="policyEngines")
    """An array of policy engine objects that exist in the account. Each policy engine object contains the engine
    metadata, status, and key identifiers for further operations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that can be used in subsequent ListPolicyEngines calls to retrieve additional results. This
    token is only present when there are more results available."""


class ListPolicyEnginesResponseDict(TypedDict):
    policy_engines: list[PolicyEngineDict]
    next_token: NotRequired[str]
