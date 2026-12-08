from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecretsManagerLocation(SdkBaseModel):
    secret_arn: str = Field(alias="secretArn")
    """The ARN of the Amazon Web Services Secrets Manager secret containing the certificate."""


class SecretsManagerLocationDict(TypedDict):
    secret_arn: str
