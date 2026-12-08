from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secrets_manager_location import SecretsManagerLocation, SecretsManagerLocationDict


class CertificateLocation(SdkBaseModel):
    """Exactly one member is set."""

    secrets_manager: Optional[SecretsManagerLocation] = Field(default=UNSET, alias="secretsManager")


class CertificateLocationDict(TypedDict):
    secrets_manager: NotRequired[SecretsManagerLocationDict]
