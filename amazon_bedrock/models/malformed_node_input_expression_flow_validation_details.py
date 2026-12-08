from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MalformedNodeInputExpressionFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node containing the malformed input expression."""

    input: str
    """The name of the input with the malformed expression."""

    cause: str
    """The error message describing why the input expression is malformed."""


class MalformedNodeInputExpressionFlowValidationDetailsDict(TypedDict):
    node: str
    input: str
    cause: str
