from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_variant import PromptVariant, PromptVariantDict


class PromptsRequestUpdatePrompt(SdkBaseModel):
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


class PromptsRequestUpdatePromptDict(TypedDict):
    name: str
    description: NotRequired[str]
    customer_encryption_key_arn: NotRequired[str]
    default_variant: NotRequired[str]
    variants: NotRequired[list[PromptVariantDict]]
