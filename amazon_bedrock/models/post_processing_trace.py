from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_invocation_input import ModelInvocationInput, ModelInvocationInputDict
from .post_processing_model_invocation_output import (
    PostProcessingModelInvocationOutput,
    PostProcessingModelInvocationOutputDict,
)


class PostProcessingTrace(SdkBaseModel):
    """Exactly one member is set."""

    model_invocation_input: Optional[ModelInvocationInput] = Field(default=UNSET, alias="modelInvocationInput")
    model_invocation_output: Optional[PostProcessingModelInvocationOutput] = Field(
        default=UNSET, alias="modelInvocationOutput"
    )


class PostProcessingTraceDict(TypedDict):
    model_invocation_input: NotRequired[ModelInvocationInputDict]
    model_invocation_output: NotRequired[PostProcessingModelInvocationOutputDict]
