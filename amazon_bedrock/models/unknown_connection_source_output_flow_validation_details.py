from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnknownConnectionSourceOutputFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection with the unknown source output."""


class UnknownConnectionSourceOutputFlowValidationDetailsDict(TypedDict):
    connection: str
