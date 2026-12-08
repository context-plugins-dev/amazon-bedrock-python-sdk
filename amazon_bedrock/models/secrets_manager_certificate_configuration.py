from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecretsManagerCertificateConfiguration(SdkBaseModel):
    secret_arn: str = Field(alias="secretArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the PEM-encoded
    certificate."""


class SecretsManagerCertificateConfigurationDict(TypedDict):
    secret_arn: str
