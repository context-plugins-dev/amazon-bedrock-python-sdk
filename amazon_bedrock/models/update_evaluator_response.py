from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_update_evaluator_response import StatusUpdateEvaluatorResponseOrStr


class UpdateEvaluatorResponse(SdkBaseModel):
    evaluator_arn: str = Field(alias="evaluatorArn")
    """The Amazon Resource Name (ARN) of the updated evaluator."""

    evaluator_id: str = Field(alias="evaluatorId")
    """The unique identifier of the updated evaluator."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the evaluator was last updated."""

    status: StatusUpdateEvaluatorResponseOrStr
    """The status of the evaluator update operation."""


class UpdateEvaluatorResponseDict(TypedDict):
    evaluator_arn: str
    evaluator_id: str
    updated_at: str
    status: StatusUpdateEvaluatorResponseOrStr
