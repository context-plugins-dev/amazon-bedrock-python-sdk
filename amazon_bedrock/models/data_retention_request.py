from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.mode_data_retention_request import ModeDataRetentionRequestOrStr


class DataRetentionRequest(SdkBaseModel):
    mode: ModeDataRetentionRequestOrStr
    """The data retention mode to set for the account."""


class DataRetentionRequestDict(TypedDict):
    mode: ModeDataRetentionRequestOrStr
