from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MultipleNodeInputConnectionsFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node containing the input with multiple connections."""

    input: str
    """The name of the input with multiple connections to it."""


class MultipleNodeInputConnectionsFlowValidationDetailsDict(TypedDict):
    node: str
    input: str
