from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnknownNodeOutputFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node with the unknown output."""

    output: str
    """The name of the unknown output."""


class UnknownNodeOutputFlowValidationDetailsDict(TypedDict):
    node: str
    output: str
