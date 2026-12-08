from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .authorization_data import AuthorizationData, AuthorizationDataDict
from .enums.listing_mode_target_summary import ListingModeTargetSummaryOrStr
from .enums.status_amazon_bedrock_targets_api import StatusAmazonBedrockTargetsApiOrStr
from .enums.target_type_amazon_bedrock_targets_api import TargetTypeAmazonBedrockTargetsApiOrStr


class TargetSummary(SdkBaseModel):
    target_id: str = Field(alias="targetId")
    """The unique identifier of the target."""

    name: str
    """The name of the target."""

    status: StatusAmazonBedrockTargetsApiOrStr
    """The current status of the target."""

    description: Optional[str] = UNSET
    """The description of the target."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the target was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the target was last updated."""

    resource_priority: Optional[int] = Field(default=UNSET, alias="resourcePriority")
    """Priority for resolving resource URI conflicts across targets. Lower values take precedence. Defaults to 1000 when
    not set."""

    last_synchronized_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastSynchronizedAt")
    """The timestamp when the target was last synchronized."""

    authorization_data: Optional[AuthorizationData] = Field(default=UNSET, alias="authorizationData")
    """Exactly one member is set."""

    target_type: Optional[TargetTypeAmazonBedrockTargetsApiOrStr] = Field(default=UNSET, alias="targetType")
    """The type of the target."""

    listing_mode: Optional[ListingModeTargetSummaryOrStr] = Field(default=UNSET, alias="listingMode")
    """The listing mode for the target. MCP resources for DEFAULT targets are cached at the control plane for faster
    access. MCP resources for DYNAMIC targets are retrieved dynamically when listing tools."""


class TargetSummaryDict(TypedDict):
    target_id: str
    name: str
    status: StatusAmazonBedrockTargetsApiOrStr
    description: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    resource_priority: NotRequired[int]
    last_synchronized_at: NotRequired[RFC3339DateTime]
    authorization_data: NotRequired[AuthorizationDataDict]
    target_type: NotRequired[TargetTypeAmazonBedrockTargetsApiOrStr]
    listing_mode: NotRequired[ListingModeTargetSummaryOrStr]
