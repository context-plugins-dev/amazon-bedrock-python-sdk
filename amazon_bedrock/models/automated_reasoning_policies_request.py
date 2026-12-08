from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_definition import (
    AutomatedReasoningPolicyDefinition,
    AutomatedReasoningPolicyDefinitionDict,
)
from .tag_model import TagModel, TagModelDict


class AutomatedReasoningPoliciesRequest(SdkBaseModel):
    name: str
    """A unique name for the Automated Reasoning policy. The name must be between 1 and 63 characters and can contain
    letters, numbers, hyphens, and underscores."""

    description: Optional[str] = UNSET
    """A description of the Automated Reasoning policy. Use this to provide context about the policy's purpose and the
    types of validations it performs."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than once. If this token
    matches a previous request, Amazon Bedrock ignores the request but doesn't return an error."""

    policy_definition: Optional[AutomatedReasoningPolicyDefinition] = Field(default=UNSET, alias="policyDefinition")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The identifier of the KMS key to use for encrypting the automated reasoning policy and its associated artifacts.
    If you don't specify a KMS key, Amazon Bedrock uses an KMS managed key for encryption. For enhanced security and
    control, you can specify a customer managed KMS key."""

    tags: Optional[list[TagModel]] = UNSET
    """A list of tags to associate with the Automated Reasoning policy. Tags help you organize and manage your
    policies."""


class AutomatedReasoningPoliciesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    client_request_token: NotRequired[str]
    policy_definition: NotRequired[AutomatedReasoningPolicyDefinitionDict]
    kms_key_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
