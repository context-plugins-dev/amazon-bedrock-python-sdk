from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MissingNodeOutputFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node missing the required output."""

    output: str
    """The name of the missing output."""


class MissingNodeOutputFlowValidationDetailsDict(TypedDict):
    node: str
    output: str
