from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_policy_engines_api import StatusAmazonBedrockPolicyEnginesApiOrStr


class CreatePolicyEngineResponse(SdkBaseModel):
    policy_engine_id: str = Field(alias="policyEngineId")
    """The unique identifier for the created policy engine. This system-generated identifier consists of the user name
    plus a 10-character generated suffix and is used for all subsequent policy engine operations."""

    name: str
    """The customer-assigned name of the created policy engine. This matches the name provided in the request and serves
    as the human-readable identifier."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the policy engine was created. This is automatically set by the service and used for auditing
    and lifecycle management."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the policy engine was last updated. For newly created policy engines, this matches the
    createdAt timestamp."""

    policy_engine_arn: str = Field(alias="policyEngineArn")
    """The Amazon Resource Name (ARN) of the created policy engine. This globally unique identifier can be used for
    cross-service references and IAM policy statements."""

    status: StatusAmazonBedrockPolicyEnginesApiOrStr
    """The current status of the policy engine. A status of ACTIVE indicates the policy engine is ready for use."""

    encryption_key_arn: Optional[str] = Field(default=UNSET, alias="encryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the policy engine data."""

    description: Optional[str] = UNSET
    """A human-readable description of the policy engine's purpose."""

    status_reasons: list[str] = Field(alias="statusReasons")
    """Additional information about the policy engine status. This provides details about any failures or the current
    state of the policy engine creation process."""


class CreatePolicyEngineResponseDict(TypedDict):
    policy_engine_id: str
    name: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    policy_engine_arn: str
    status: StatusAmazonBedrockPolicyEnginesApiOrStr
    encryption_key_arn: NotRequired[str]
    description: NotRequired[str]
    status_reasons: list[str]
