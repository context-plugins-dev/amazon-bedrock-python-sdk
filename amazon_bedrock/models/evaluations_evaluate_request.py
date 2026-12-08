from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_input import EvaluationInput, EvaluationInputDict
from .evaluation_reference_input import EvaluationReferenceInput, EvaluationReferenceInputDict
from .evaluation_target import EvaluationTarget, EvaluationTargetDict


class EvaluationsEvaluateRequest(SdkBaseModel):
    evaluation_input: EvaluationInput = Field(alias="evaluationInput")
    """Exactly one member is set."""

    evaluation_target: Optional[EvaluationTarget] = Field(default=UNSET, alias="evaluationTarget")
    """Exactly one member is set."""

    evaluation_reference_inputs: Optional[list[EvaluationReferenceInput]] = Field(
        default=UNSET, alias="evaluationReferenceInputs"
    )
    """Ground truth data to compare against agent responses during evaluation. Allows to provide expected responses,
    assertions, and expected tool trajectories at different evaluation levels. Session-level reference inputs apply to
    the entire conversation, while trace-level reference inputs target specific request-response interactions identified
    by trace ID."""


class EvaluationsEvaluateRequestDict(TypedDict):
    evaluation_input: EvaluationInputDict
    evaluation_target: NotRequired[EvaluationTargetDict]
    evaluation_reference_inputs: NotRequired[list[EvaluationReferenceInputDict]]
