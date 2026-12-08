from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.enforcement_mode import EnforcementModeOrStr
from .enums.status_without_ready import StatusWithoutReadyOrStr


class GetPolicySummaryResponse(SdkBaseModel):
    policy_id: str = Field(alias="policyId")
    """The unique identifier of the policy."""

    name: str
    """The customer-assigned name of the policy."""

    policy_engine_id: str = Field(alias="policyEngineId")
    """The identifier of the policy engine that manages this policy."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy was originally created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last modified."""

    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the policy."""

    status: StatusWithoutReadyOrStr
    """The current status of the policy."""

    enforcement_mode: Optional[EnforcementModeOrStr] = Field(default=UNSET, alias="enforcementMode")
    """The current enforcement mode of the policy."""


class GetPolicySummaryResponseDict(TypedDict):
    policy_id: str
    name: str
    policy_engine_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_arn: str
    status: StatusWithoutReadyOrStr
    enforcement_mode: NotRequired[EnforcementModeOrStr]
