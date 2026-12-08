from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state import StateOrStr


class DocumentOutputAdditionalFileFormat(SdkBaseModel):
    state: StateOrStr


class DocumentOutputAdditionalFileFormatDict(TypedDict):
    state: StateOrStr
