from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_variant import PromptVariant, PromptVariantDict


class PromptsRequest(SdkBaseModel):
    name: str
    """A name for the prompt."""

    description: Optional[str] = UNSET
    """A description for the prompt."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key to encrypt the prompt."""

    default_variant: Optional[str] = Field(default=UNSET, alias="defaultVariant")
    """The name of the default variant for the prompt. This value must match the name field in the relevant
    PromptVariant object."""

    variants: Optional[list[PromptVariant]] = UNSET
    """A list of objects, each containing details about a variant of the prompt."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency."""

    tags: Optional[dict[str, str]] = UNSET
    """Any tags that you want to attach to the prompt. For more information, see Tagging resources in Amazon Bedrock."""


class PromptsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    customer_encryption_key_arn: NotRequired[str]
    default_variant: NotRequired[str]
    variants: NotRequired[list[PromptVariantDict]]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
