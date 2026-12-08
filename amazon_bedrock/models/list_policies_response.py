from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy import Policy, PolicyDict


class ListPoliciesResponse(SdkBaseModel):
    policies: list[Policy]
    """An array of policy objects that match the specified criteria. Each policy object contains the policy metadata,
    status, and key identifiers for further operations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that can be used in subsequent ListPolicies calls to retrieve additional results. This token
    is only present when there are more results available."""


class ListPoliciesResponseDict(TypedDict):
    policies: list[PolicyDict]
    next_token: NotRequired[str]
