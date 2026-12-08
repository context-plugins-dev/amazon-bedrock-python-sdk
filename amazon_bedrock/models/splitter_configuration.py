from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state import StateOrStr


class SplitterConfiguration(SdkBaseModel):
    state: Optional[StateOrStr] = UNSET


class SplitterConfigurationDict(TypedDict):
    state: NotRequired[StateOrStr]
