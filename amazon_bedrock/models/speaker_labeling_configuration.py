from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state import StateOrStr


class SpeakerLabelingConfiguration(SdkBaseModel):
    state: StateOrStr


class SpeakerLabelingConfigurationDict(TypedDict):
    state: StateOrStr
