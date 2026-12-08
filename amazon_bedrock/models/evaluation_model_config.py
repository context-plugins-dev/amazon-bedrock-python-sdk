from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_bedrock_model import EvaluationBedrockModel, EvaluationBedrockModelDict
from .evaluation_precomputed_inference_source import (
    EvaluationPrecomputedInferenceSource,
    EvaluationPrecomputedInferenceSourceDict,
)


class EvaluationModelConfig(SdkBaseModel):
    """Exactly one member is set."""

    bedrock_model: Optional[EvaluationBedrockModel] = Field(default=UNSET, alias="bedrockModel")
    precomputed_inference_source: Optional[EvaluationPrecomputedInferenceSource] = Field(
        default=UNSET, alias="precomputedInferenceSource"
    )


class EvaluationModelConfigDict(TypedDict):
    bedrock_model: NotRequired[EvaluationBedrockModelDict]
    precomputed_inference_source: NotRequired[EvaluationPrecomputedInferenceSourceDict]
