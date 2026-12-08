from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerSideEncryptionConfiguration(SdkBaseModel):
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the resource."""


class ServerSideEncryptionConfigurationDict(TypedDict):
    kms_key_arn: NotRequired[str]
