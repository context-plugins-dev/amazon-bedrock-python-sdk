from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RetrieveAndGenerateSessionConfiguration(SdkBaseModel):
    kms_key_arn: str = Field(alias="kmsKeyArn")
    """The ARN of the KMS key encrypting the session."""


class RetrieveAndGenerateSessionConfigurationDict(TypedDict):
    kms_key_arn: str
