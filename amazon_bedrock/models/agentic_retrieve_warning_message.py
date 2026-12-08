from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgenticRetrieveWarningMessage(SdkBaseModel):
    message: str
    """The warning message text."""


class AgenticRetrieveWarningMessageDict(TypedDict):
    message: str
