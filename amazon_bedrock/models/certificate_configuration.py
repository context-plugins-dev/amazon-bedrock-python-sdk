from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_certificate_configuration import S3CertificateConfiguration, S3CertificateConfigurationDict
from .secrets_manager_certificate_configuration import (
    SecretsManagerCertificateConfiguration,
    SecretsManagerCertificateConfigurationDict,
)


class CertificateConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[S3CertificateConfiguration] = UNSET
    secrets_manager: Optional[SecretsManagerCertificateConfiguration] = Field(default=UNSET, alias="secretsManager")


class CertificateConfigurationDict(TypedDict):
    s3: NotRequired[S3CertificateConfigurationDict]
    secrets_manager: NotRequired[SecretsManagerCertificateConfigurationDict]
