from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnknownConnectionSourceFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection with the unknown source."""


class UnknownConnectionSourceFlowValidationDetailsDict(TypedDict):
    connection: str
