from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_batch_evaluation_response import StatusDeleteBatchEvaluationResponseOrStr


class DeleteBatchEvaluationResponse(SdkBaseModel):
    batch_evaluation_id: str = Field(alias="batchEvaluationId")
    """The unique identifier of the deleted batch evaluation."""

    batch_evaluation_arn: str = Field(alias="batchEvaluationArn")
    """The Amazon Resource Name (ARN) of the deleted batch evaluation."""

    status: StatusDeleteBatchEvaluationResponseOrStr
    """The status of the batch evaluation deletion operation."""


class DeleteBatchEvaluationResponseDict(TypedDict):
    batch_evaluation_id: str
    batch_evaluation_arn: str
    status: StatusDeleteBatchEvaluationResponseOrStr
