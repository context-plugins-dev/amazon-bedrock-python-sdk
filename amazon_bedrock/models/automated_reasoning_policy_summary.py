from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AutomatedReasoningPolicySummary(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the policy."""

    name: str
    """The name of the policy."""

    description: Optional[str] = UNSET
    """The description of the policy."""

    version: str
    """The version of the policy."""

    policy_id: str = Field(alias="policyId")
    """The unique identifier of the policy."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last updated."""


class AutomatedReasoningPolicySummaryDict(TypedDict):
    policy_arn: str
    name: str
    description: NotRequired[str]
    version: str
    policy_id: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
