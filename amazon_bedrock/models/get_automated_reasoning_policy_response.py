from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetAutomatedReasoningPolicyResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the policy."""

    name: str
    """The name of the policy."""

    version: str
    """The version of the policy."""

    policy_id: str = Field(alias="policyId")
    """The unique identifier of the policy."""

    description: Optional[str] = UNSET
    """The description of the policy."""

    definition_hash: str = Field(alias="definitionHash")
    """The hash of the policy definition used as a concurrency token."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the automated reasoning policy and its associated
    artifacts. If a KMS key is not provided during the initial CreateAutomatedReasoningPolicyRequest, the kmsKeyArn
    won't be included in the GetAutomatedReasoningPolicyResponse."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the policy was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy was last updated."""


class GetAutomatedReasoningPolicyResponseDict(TypedDict):
    policy_arn: str
    name: str
    version: str
    policy_id: str
    description: NotRequired[str]
    definition_hash: str
    kms_key_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: RFC3339DateTime
