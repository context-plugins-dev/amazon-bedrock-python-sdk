from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .kms_configuration import KmsConfiguration, KmsConfigurationDict


class ResetTokenVaultKeyMaterialResponse(SdkBaseModel):
    token_vault_id: str = Field(alias="tokenVaultId")
    """The ID of the token vault."""

    kms_configuration: KmsConfiguration = Field(alias="kmsConfiguration")
    last_modified_date: str = Field(alias="lastModifiedDate")
    """The timestamp when the token vault was last modified."""


class ResetTokenVaultKeyMaterialResponseDict(TypedDict):
    token_vault_id: str
    kms_configuration: KmsConfigurationDict
    last_modified_date: str
