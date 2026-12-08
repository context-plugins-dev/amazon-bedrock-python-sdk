from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.expected_type_mismatched_node_output_type_flow_validation_details import (
    ExpectedTypeMismatchedNodeOutputTypeFlowValidationDetailsOrStr,
)


class MismatchedNodeOutputTypeFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node containing the output with the mismatched data type."""

    output: str
    """The name of the output with the mismatched data type."""

    expected_type: ExpectedTypeMismatchedNodeOutputTypeFlowValidationDetailsOrStr = Field(alias="expectedType")
    """The expected data type for the node output."""


class MismatchedNodeOutputTypeFlowValidationDetailsDict(TypedDict):
    node: str
    output: str
    expected_type: ExpectedTypeMismatchedNodeOutputTypeFlowValidationDetailsOrStr
