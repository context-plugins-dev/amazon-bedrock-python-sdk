from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .policy_generation_asset import PolicyGenerationAsset, PolicyGenerationAssetDict


class ListPolicyGenerationAssetsResponse(SdkBaseModel):
    policy_generation_assets: Optional[list[PolicyGenerationAsset]] = Field(
        default=UNSET, alias="policyGenerationAssets"
    )
    """An array of generated policy assets including Dogwood policies and related artifacts from the AI-powered policy
    generation process. Each asset represents a different policy option or variation generated from the original natural
    language input."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token that can be used in subsequent ListPolicyGenerationAssets calls to retrieve additional assets.
    This token is only present when there are more generated policy assets available beyond the current response."""


class ListPolicyGenerationAssetsResponseDict(TypedDict):
    policy_generation_assets: NotRequired[list[PolicyGenerationAssetDict]]
    next_token: NotRequired[str]
