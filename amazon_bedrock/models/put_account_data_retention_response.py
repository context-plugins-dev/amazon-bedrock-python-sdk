from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.mode_put_account_data_retention_response import ModePutAccountDataRetentionResponseOrStr


class PutAccountDataRetentionResponse(SdkBaseModel):
    mode: ModePutAccountDataRetentionResponseOrStr
    """The data retention mode set for the account."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The time at which the data retention mode was last updated."""


class PutAccountDataRetentionResponseDict(TypedDict):
    mode: ModePutAccountDataRetentionResponseOrStr
    updated_at: NotRequired[RFC3339DateTime]
