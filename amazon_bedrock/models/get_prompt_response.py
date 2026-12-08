from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .prompt_variant import PromptVariant, PromptVariantDict


class GetPromptResponse(SdkBaseModel):
    name: str
    """The name of the prompt."""

    description: Optional[str] = UNSET
    """The descriptino of the prompt."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key that the prompt is encrypted with."""

    default_variant: Optional[str] = Field(default=UNSET, alias="defaultVariant")
    """The name of the default variant for the prompt. This value must match the name field in the relevant
    PromptVariant object."""

    variants: Optional[list[PromptVariant]] = UNSET
    """A list of objects, each containing details about a variant of the prompt."""

    id: str
    """The unique identifier of the prompt."""

    arn: str
    """The Amazon Resource Name (ARN) of the prompt or the prompt version (if you specified a version in the
    request)."""

    version: str
    """The version of the prompt."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the prompt was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the prompt was last updated."""


class GetPromptResponseDict(TypedDict):
    name: str
    description: NotRequired[str]
    customer_encryption_key_arn: NotRequired[str]
    default_variant: NotRequired[str]
    variants: NotRequired[list[PromptVariantDict]]
    id: str
    arn: str
    version: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
