from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.expected_type import ExpectedTypeOrStr


class MismatchedNodeInputTypeFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node containing the input with the mismatched data type."""

    input: str
    """The name of the input with the mismatched data type."""

    expected_type: ExpectedTypeOrStr = Field(alias="expectedType")
    """The expected data type for the node input."""


class MismatchedNodeInputTypeFlowValidationDetailsDict(TypedDict):
    node: str
    input: str
    expected_type: ExpectedTypeOrStr
