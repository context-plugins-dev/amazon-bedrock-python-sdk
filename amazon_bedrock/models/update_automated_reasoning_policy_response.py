from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateAutomatedReasoningPolicyResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the updated policy."""

    name: str
    """The updated name of the policy."""

    definition_hash: str = Field(alias="definitionHash")
    """The hash of the updated policy definition."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last updated."""


class UpdateAutomatedReasoningPolicyResponseDict(TypedDict):
    policy_arn: str
    name: str
    definition_hash: str
    updated_at: RFC3339DateTime
