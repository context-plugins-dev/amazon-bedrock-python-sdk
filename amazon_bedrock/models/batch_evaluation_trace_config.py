from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchEvaluationTraceConfig(SdkBaseModel):
    batch_evaluation_arn: str = Field(alias="batchEvaluationArn")
    """The ARN of the completed batch evaluation to use as the trace source."""


class BatchEvaluationTraceConfigDict(TypedDict):
    batch_evaluation_arn: str
