from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgenticRetrieveFailure(SdkBaseModel):
    message: str
    """A message describing the failure."""


class AgenticRetrieveFailureDict(TypedDict):
    message: str
