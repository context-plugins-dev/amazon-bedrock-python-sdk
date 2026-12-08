from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.state import StateOrStr


class DocumentStandardGenerativeField(SdkBaseModel):
    state: StateOrStr


class DocumentStandardGenerativeFieldDict(TypedDict):
    state: StateOrStr
