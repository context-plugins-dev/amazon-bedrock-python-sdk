from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationModelConfigSummary(SdkBaseModel):
    bedrock_model_identifiers: Optional[list[str]] = Field(default=UNSET, alias="bedrockModelIdentifiers")
    """The Amazon Resource Names (ARNs) of the models used for the evaluation job."""

    precomputed_inference_source_identifiers: Optional[list[str]] = Field(
        default=UNSET, alias="precomputedInferenceSourceIdentifiers"
    )
    """A label that identifies the models used for a model evaluation job where you provide your own inference response
    data."""


class EvaluationModelConfigSummaryDict(TypedDict):
    bedrock_model_identifiers: NotRequired[list[str]]
    precomputed_inference_source_identifiers: NotRequired[list[str]]
