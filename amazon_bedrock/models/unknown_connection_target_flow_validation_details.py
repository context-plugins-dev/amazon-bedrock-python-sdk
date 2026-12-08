from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnknownConnectionTargetFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection with the unknown target."""


class UnknownConnectionTargetFlowValidationDetailsDict(TypedDict):
    connection: str
