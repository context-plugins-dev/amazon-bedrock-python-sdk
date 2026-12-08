from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state import StateOrStr


class ChannelLabelingConfiguration(SdkBaseModel):
    state: StateOrStr


class ChannelLabelingConfigurationDict(TypedDict):
    state: StateOrStr
