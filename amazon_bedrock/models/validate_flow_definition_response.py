from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .flow_validation import FlowValidation, FlowValidationDict


class ValidateFlowDefinitionResponse(SdkBaseModel):
    validations: list[FlowValidation]
    """Contains an array of objects, each of which contains an error identified by validation."""


class ValidateFlowDefinitionResponseDict(TypedDict):
    validations: list[FlowValidationDict]
