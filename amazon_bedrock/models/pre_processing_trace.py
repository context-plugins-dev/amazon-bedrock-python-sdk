from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_invocation_input import ModelInvocationInput, ModelInvocationInputDict
from .pre_processing_model_invocation_output import (
    PreProcessingModelInvocationOutput,
    PreProcessingModelInvocationOutputDict,
)


class PreProcessingTrace(SdkBaseModel):
    """Exactly one member is set."""

    model_invocation_input: Optional[ModelInvocationInput] = Field(default=UNSET, alias="modelInvocationInput")
    model_invocation_output: Optional[PreProcessingModelInvocationOutput] = Field(
        default=UNSET, alias="modelInvocationOutput"
    )


class PreProcessingTraceDict(TypedDict):
    model_invocation_input: NotRequired[ModelInvocationInputDict]
    model_invocation_output: NotRequired[PreProcessingModelInvocationOutputDict]
