from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr
from .enums.type_audio_standard_generative_field import TypeAudioStandardGenerativeFieldOrStr


class AudioStandardGenerativeField(SdkBaseModel):
    state: StateOrStr
    types: Optional[list[TypeAudioStandardGenerativeFieldOrStr]] = UNSET


class AudioStandardGenerativeFieldDict(TypedDict):
    state: StateOrStr
    types: NotRequired[list[TypeAudioStandardGenerativeFieldOrStr]]
