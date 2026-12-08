from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invocation_input import InvocationInput, InvocationInputDict
from .model_invocation_input import ModelInvocationInput, ModelInvocationInputDict
from .observation import Observation, ObservationDict
from .orchestration_model_invocation_output import (
    OrchestrationModelInvocationOutput,
    OrchestrationModelInvocationOutputDict,
)
from .rationale import Rationale, RationaleDict


class OrchestrationTrace(SdkBaseModel):
    """Exactly one member is set."""

    rationale: Optional[Rationale] = UNSET
    invocation_input: Optional[InvocationInput] = Field(default=UNSET, alias="invocationInput")
    observation: Optional[Observation] = UNSET
    model_invocation_input: Optional[ModelInvocationInput] = Field(default=UNSET, alias="modelInvocationInput")
    model_invocation_output: Optional[OrchestrationModelInvocationOutput] = Field(
        default=UNSET, alias="modelInvocationOutput"
    )


class OrchestrationTraceDict(TypedDict):
    rationale: NotRequired[RationaleDict]
    invocation_input: NotRequired[InvocationInputDict]
    observation: NotRequired[ObservationDict]
    model_invocation_input: NotRequired[ModelInvocationInputDict]
    model_invocation_output: NotRequired[OrchestrationModelInvocationOutputDict]
