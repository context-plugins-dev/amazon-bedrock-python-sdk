from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvalidLoopBoundaryFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection that violates loop boundary rules."""

    source: str
    """The source node of the connection that violates DoWhile loop boundary rules."""

    target: str
    """The target node of the connection that violates DoWhile loop boundary rules."""


class InvalidLoopBoundaryFlowValidationDetailsDict(TypedDict):
    connection: str
    source: str
    target: str
