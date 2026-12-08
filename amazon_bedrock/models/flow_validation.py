from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity import SeverityOrStr
from .enums.type_flow_validation import TypeFlowValidationOrStr
from .flow_validation_details import FlowValidationDetails, FlowValidationDetailsDict


class FlowValidation(SdkBaseModel):
    message: str
    """A message describing the validation error."""

    severity: SeverityOrStr
    """The severity of the issue described in the message."""

    details: Optional[FlowValidationDetails] = UNSET
    """Exactly one member is set."""

    type_: Optional[TypeFlowValidationOrStr] = Field(default=UNSET, alias="type")
    """The type of validation issue encountered in the flow."""


class FlowValidationDict(TypedDict):
    message: str
    severity: SeverityOrStr
    details: NotRequired[FlowValidationDetailsDict]
    type_: NotRequired[TypeFlowValidationOrStr]
