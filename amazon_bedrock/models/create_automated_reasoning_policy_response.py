from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateAutomatedReasoningPolicyResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy that you created."""

    version: str
    """The version number of the newly created Automated Reasoning policy. The initial version is always DRAFT."""

    name: str
    """The name of the Automated Reasoning policy."""

    description: Optional[str] = UNSET
    """The description of the Automated Reasoning policy."""

    definition_hash: Optional[str] = Field(default=UNSET, alias="definitionHash")
    """The hash of the policy definition. This is used as a concurrency token for creating policy versions that you can
    use in your application."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last updated."""


class CreateAutomatedReasoningPolicyResponseDict(TypedDict):
    policy_arn: str
    version: str
    name: str
    description: NotRequired[str]
    definition_hash: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
