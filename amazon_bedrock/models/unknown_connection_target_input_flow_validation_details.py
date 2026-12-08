from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnknownConnectionTargetInputFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection with the unknown target input."""


class UnknownConnectionTargetInputFlowValidationDetailsDict(TypedDict):
    connection: str
