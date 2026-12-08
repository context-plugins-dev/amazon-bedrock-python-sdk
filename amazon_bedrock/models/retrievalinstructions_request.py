from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_instruction_content import RetrievalInstructionContent, RetrievalInstructionContentDict


class RetrievalinstructionsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A caller-supplied token that makes a retried create return the existing resource rather than a second one. The
    window is 8 hours."""

    name: str
    """Specifies the name of the retrieval instruction."""

    instruction: RetrievalInstructionContent
    description: Optional[str] = UNSET
    """Specifies a description of the retrieval instruction."""

    customer_encryption_key_arn: Optional[str] = Field(default=UNSET, alias="customerEncryptionKeyArn")
    """The Amazon Resource Name (ARN) of a customer managed AWS Key Management Service (AWS KMS) key used to encrypt the
    instruction content at rest. If you omit it, the service uses an AWS owned key. You fix the key at create and cannot
    change it later."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags for the retrieval instruction."""


class RetrievalinstructionsRequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    instruction: RetrievalInstructionContentDict
    description: NotRequired[str]
    customer_encryption_key_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
