from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr


class ModalityProcessingConfiguration(SdkBaseModel):
    state: Optional[StateOrStr] = UNSET


class ModalityProcessingConfigurationDict(TypedDict):
    state: NotRequired[StateOrStr]
