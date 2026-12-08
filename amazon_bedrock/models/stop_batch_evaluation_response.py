from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_stop_batch_evaluation_response import StatusStopBatchEvaluationResponseOrStr


class StopBatchEvaluationResponse(SdkBaseModel):
    batch_evaluation_id: str = Field(alias="batchEvaluationId")
    """The unique identifier of the stopped batch evaluation."""

    batch_evaluation_arn: str = Field(alias="batchEvaluationArn")
    """The Amazon Resource Name (ARN) of the stopped batch evaluation."""

    status: StatusStopBatchEvaluationResponseOrStr
    """The status of the batch evaluation after the stop request."""

    description: Optional[str] = UNSET
    """The description of the batch evaluation."""


class StopBatchEvaluationResponseDict(TypedDict):
    batch_evaluation_id: str
    batch_evaluation_arn: str
    status: StatusStopBatchEvaluationResponseOrStr
    description: NotRequired[str]
