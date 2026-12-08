from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnfulfilledNodeInputFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node containing the unfulfilled input."""

    input: str
    """The name of the unfulfilled input. An input is unfulfilled if there are no data connections to it."""


class UnfulfilledNodeInputFlowValidationDetailsDict(TypedDict):
    node: str
    input: str
