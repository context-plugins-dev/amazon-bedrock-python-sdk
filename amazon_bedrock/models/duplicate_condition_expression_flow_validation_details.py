from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DuplicateConditionExpressionFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node containing the duplicate condition expressions."""

    expression: str
    """The duplicated condition expression."""


class DuplicateConditionExpressionFlowValidationDetailsDict(TypedDict):
    node: str
    expression: str
