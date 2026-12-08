from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_type import KeyTypeOrStr


class KmsConfiguration(SdkBaseModel):
    key_type: KeyTypeOrStr = Field(alias="keyType")
    """The type of KMS key (CustomerManagedKey or ServiceManagedKey)."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key."""


class KmsConfigurationDict(TypedDict):
    key_type: KeyTypeOrStr
    kms_key_arn: NotRequired[str]
