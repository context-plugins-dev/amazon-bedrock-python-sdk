from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MissingNodeInputFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node missing the required input."""

    input: str
    """The name of the missing input."""


class MissingNodeInputFlowValidationDetailsDict(TypedDict):
    node: str
    input: str
