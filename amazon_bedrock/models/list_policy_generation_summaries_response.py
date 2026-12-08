from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_generation_summary import PolicyGenerationSummary, PolicyGenerationSummaryDict


class ListPolicyGenerationSummariesResponse(SdkBaseModel):
    policy_generations: list[PolicyGenerationSummary] = Field(alias="policyGenerations")
    """An array of policy generation summary objects that match the specified criteria. Each summary contains resource
    identifiers, status, timestamps, and findings without customer-encrypted content."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that can be used in subsequent ListPolicyGenerationSummaries calls to retrieve additional
    results. This token is only present when there are more results available."""


class ListPolicyGenerationSummariesResponseDict(TypedDict):
    policy_generations: list[PolicyGenerationSummaryDict]
    next_token: NotRequired[str]
