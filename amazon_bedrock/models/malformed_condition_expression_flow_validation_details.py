from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MalformedConditionExpressionFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node containing the malformed condition expression."""

    condition: str
    """The name of the malformed condition."""

    cause: str
    """The error message describing why the condition expression is malformed."""


class MalformedConditionExpressionFlowValidationDetailsDict(TypedDict):
    node: str
    condition: str
    cause: str
