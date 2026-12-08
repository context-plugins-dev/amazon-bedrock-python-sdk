from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnknownNodeInputFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the unknown input."""

    input: str
    """The name of the node with the unknown input."""


class UnknownNodeInputFlowValidationDetailsDict(TypedDict):
    node: str
    input: str
