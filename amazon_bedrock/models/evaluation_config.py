from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_evaluation_config import AutomatedEvaluationConfig, AutomatedEvaluationConfigDict
from .human_evaluation_config import HumanEvaluationConfig, HumanEvaluationConfigDict


class EvaluationConfig(SdkBaseModel):
    """Exactly one member is set."""

    automated: Optional[AutomatedEvaluationConfig] = UNSET
    human: Optional[HumanEvaluationConfig] = UNSET


class EvaluationConfigDict(TypedDict):
    automated: NotRequired[AutomatedEvaluationConfigDict]
    human: NotRequired[HumanEvaluationConfigDict]
