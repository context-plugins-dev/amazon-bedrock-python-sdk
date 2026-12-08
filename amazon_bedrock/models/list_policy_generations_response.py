from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_generation import PolicyGeneration, PolicyGenerationDict


class ListPolicyGenerationsResponse(SdkBaseModel):
    policy_generations: list[PolicyGeneration] = Field(alias="policyGenerations")
    """An array of policy generation objects that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token for retrieving additional policy generations if more results are available."""


class ListPolicyGenerationsResponseDict(TypedDict):
    policy_generations: list[PolicyGenerationDict]
    next_token: NotRequired[str]
