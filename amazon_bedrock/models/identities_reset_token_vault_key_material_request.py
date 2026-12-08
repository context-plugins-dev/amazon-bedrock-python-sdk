from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesResetTokenVaultKeyMaterialRequest(SdkBaseModel):
    token_vault_id: str = Field(alias="tokenVaultId")
    """The unique identifier of the token vault to reset. To reset your account's default token vault, specify
    default."""


class IdentitiesResetTokenVaultKeyMaterialRequestDict(TypedDict):
    token_vault_id: str
