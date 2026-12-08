from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_model_config import EvaluationModelConfig, EvaluationModelConfigDict
from .rag_config import RagConfig, RagConfigDict


class EvaluationInferenceConfig(SdkBaseModel):
    """Exactly one member is set."""

    models: Optional[list[EvaluationModelConfig]] = UNSET
    """Specifies the inference models."""

    rag_configs: Optional[list[RagConfig]] = Field(default=UNSET, alias="ragConfigs")
    """Contains the configuration details of the inference for a knowledge base evaluation job, including either the
    retrieval only configuration or the retrieval with response generation configuration."""


class EvaluationInferenceConfigDict(TypedDict):
    models: NotRequired[list[EvaluationModelConfigDict]]
    rag_configs: NotRequired[list[RagConfigDict]]
