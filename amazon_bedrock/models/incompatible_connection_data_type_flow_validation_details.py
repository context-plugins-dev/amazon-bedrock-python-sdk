from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IncompatibleConnectionDataTypeFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection with incompatible data types."""


class IncompatibleConnectionDataTypeFlowValidationDetailsDict(TypedDict):
    connection: str
