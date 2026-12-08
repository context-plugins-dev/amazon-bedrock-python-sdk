from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyEnginesRequest(SdkBaseModel):
    name: str
    """The customer-assigned immutable name for the policy engine. This name identifies the policy engine and cannot be
    changed after creation."""

    description: Optional[str] = UNSET
    """A human-readable description of the policy engine's purpose and scope (1-4,096 characters). This helps
    administrators understand the policy engine's role in the overall governance strategy. Document which Gateway this
    engine will be associated with, what types of tools or workflows it governs, and the team or service responsible for
    maintaining it. Clear descriptions are essential when managing multiple policy engines across different services or
    environments."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a
    request with the same client token, the service returns the same response without creating a duplicate policy
    engine."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to an AgentCore Policy. Tags enable you to categorize your resources in
    different ways, for example, by purpose, owner, or environment."""


class PolicyEnginesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    client_token: NotRequired[str]
    encryption_key_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
