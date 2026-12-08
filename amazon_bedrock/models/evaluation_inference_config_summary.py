from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_model_config_summary import EvaluationModelConfigSummary, EvaluationModelConfigSummaryDict
from .evaluation_rag_config_summary import EvaluationRagConfigSummary, EvaluationRagConfigSummaryDict


class EvaluationInferenceConfigSummary(SdkBaseModel):
    model_config_summary: Optional[EvaluationModelConfigSummary] = Field(default=UNSET, alias="modelConfigSummary")
    rag_config_summary: Optional[EvaluationRagConfigSummary] = Field(default=UNSET, alias="ragConfigSummary")


class EvaluationInferenceConfigSummaryDict(TypedDict):
    model_config_summary: NotRequired[EvaluationModelConfigSummaryDict]
    rag_config_summary: NotRequired[EvaluationRagConfigSummaryDict]
