from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_evaluator_response import StatusDeleteEvaluatorResponseOrStr


class DeleteEvaluatorResponse(SdkBaseModel):
    evaluator_arn: str = Field(alias="evaluatorArn")
    """The Amazon Resource Name (ARN) of the deleted evaluator."""

    evaluator_id: str = Field(alias="evaluatorId")
    """The unique identifier of the deleted evaluator."""

    status: StatusDeleteEvaluatorResponseOrStr
    """The status of the evaluator deletion operation."""


class DeleteEvaluatorResponseDict(TypedDict):
    evaluator_arn: str
    evaluator_id: str
    status: StatusDeleteEvaluatorResponseOrStr
