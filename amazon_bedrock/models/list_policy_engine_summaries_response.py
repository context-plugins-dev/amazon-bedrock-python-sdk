from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_engine_summary import PolicyEngineSummary, PolicyEngineSummaryDict


class ListPolicyEngineSummariesResponse(SdkBaseModel):
    policy_engines: list[PolicyEngineSummary] = Field(alias="policyEngines")
    """An array of policy engine summary objects that exist in the account. Each summary contains resource identifiers,
    status, and timestamps without customer-encrypted content."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that can be used in subsequent ListPolicyEngineSummaries calls to retrieve additional results.
    This token is only present when there are more results available."""


class ListPolicyEngineSummariesResponseDict(TypedDict):
    policy_engines: list[PolicyEngineSummaryDict]
    next_token: NotRequired[str]
