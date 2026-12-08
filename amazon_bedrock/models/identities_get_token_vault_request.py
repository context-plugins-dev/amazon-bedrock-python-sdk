from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IdentitiesGetTokenVaultRequest(SdkBaseModel):
    token_vault_id: Optional[str] = Field(default=UNSET, alias="tokenVaultId")
    """The unique identifier of the token vault to retrieve."""


class IdentitiesGetTokenVaultRequestDict(TypedDict):
    token_vault_id: NotRequired[str]
