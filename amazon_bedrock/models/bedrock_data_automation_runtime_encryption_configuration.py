from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockDataAutomationRuntimeEncryptionConfiguration(SdkBaseModel):
    kms_key_id: str = Field(alias="kmsKeyId")
    """Customer KMS key used for encryption"""

    kms_encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="kmsEncryptionContext")
    """KMS encryption context."""


class BedrockDataAutomationRuntimeEncryptionConfigurationDict(TypedDict):
    kms_key_id: str
    kms_encryption_context: NotRequired[dict[str, str]]
