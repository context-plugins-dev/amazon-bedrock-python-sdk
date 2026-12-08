from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kms_configuration import KmsConfiguration, KmsConfigurationDict


class IdentitiesSetTokenVaultCmkRequest(SdkBaseModel):
    token_vault_id: Optional[str] = Field(default=UNSET, alias="tokenVaultId")
    """The unique identifier of the token vault to update."""

    kms_configuration: KmsConfiguration = Field(alias="kmsConfiguration")


class IdentitiesSetTokenVaultCmkRequestDict(TypedDict):
    token_vault_id: NotRequired[str]
    kms_configuration: KmsConfigurationDict
