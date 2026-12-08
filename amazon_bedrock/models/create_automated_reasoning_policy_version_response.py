from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateAutomatedReasoningPolicyVersionResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The versioned Amazon Resource Name (ARN) of the policy version."""

    version: str
    """The version number of the policy version."""

    name: str
    """The name of the policy version."""

    description: Optional[str] = UNSET
    """The description of the policy version."""

    definition_hash: str = Field(alias="definitionHash")
    """The hash of the policy definition for this version."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy version was created."""


class CreateAutomatedReasoningPolicyVersionResponseDict(TypedDict):
    policy_arn: str
    version: str
    name: str
    description: NotRequired[str]
    definition_hash: str
    created_at: RFC3339DateTime
