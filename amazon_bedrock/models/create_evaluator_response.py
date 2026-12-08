from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_create_evaluator_response import StatusCreateEvaluatorResponseOrStr


class CreateEvaluatorResponse(SdkBaseModel):
    evaluator_arn: str = Field(alias="evaluatorArn")
    """The Amazon Resource Name (ARN) of the created evaluator."""

    evaluator_id: str = Field(alias="evaluatorId")
    """The unique identifier of the created evaluator."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the evaluator was created."""

    status: StatusCreateEvaluatorResponseOrStr
    """The status of the evaluator creation operation."""


class CreateEvaluatorResponseDict(TypedDict):
    evaluator_arn: str
    evaluator_id: str
    created_at: str
    status: StatusCreateEvaluatorResponseOrStr
