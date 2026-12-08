from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CyclicConnectionFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection that causes the cycle in the flow."""


class CyclicConnectionFlowValidationDetailsDict(TypedDict):
    connection: str
