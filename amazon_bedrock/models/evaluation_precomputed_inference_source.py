from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationPrecomputedInferenceSource(SdkBaseModel):
    inference_source_identifier: str = Field(alias="inferenceSourceIdentifier")
    """A label that identifies a model used in a model evaluation job where you provide your own inference response
    data."""


class EvaluationPrecomputedInferenceSourceDict(TypedDict):
    inference_source_identifier: str
