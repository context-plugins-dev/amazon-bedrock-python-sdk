from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Secret(SdkBaseModel):
    secret_arn: str = Field(alias="secretArn")
    """The Amazon Resource Name (ARN) of the secret in Amazon Web Services Secrets Manager."""


class SecretDict(TypedDict):
    secret_arn: str
