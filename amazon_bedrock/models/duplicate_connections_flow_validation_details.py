from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DuplicateConnectionsFlowValidationDetails(SdkBaseModel):
    source: str
    """The name of the source node where the duplicate connection starts."""

    target: str
    """The name of the target node where the duplicate connection ends."""


class DuplicateConnectionsFlowValidationDetailsDict(TypedDict):
    source: str
    target: str
