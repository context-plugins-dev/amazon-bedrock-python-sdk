from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PolicyGenerationDetails(SdkBaseModel):
    policy_generation_id: str = Field(alias="policyGenerationId")
    """The unique identifier for this policy generation request."""

    policy_generation_asset_id: str = Field(alias="policyGenerationAssetId")
    """The unique identifier for this generated policy asset within the policy generation request."""


class PolicyGenerationDetailsDict(TypedDict):
    policy_generation_id: str
    policy_generation_asset_id: str
