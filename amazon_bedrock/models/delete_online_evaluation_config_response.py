from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_online_evaluation_config_response import StatusDeleteOnlineEvaluationConfigResponseOrStr


class DeleteOnlineEvaluationConfigResponse(SdkBaseModel):
    online_evaluation_config_arn: str = Field(alias="onlineEvaluationConfigArn")
    """The Amazon Resource Name (ARN) of the deleted online evaluation configuration."""

    online_evaluation_config_id: str = Field(alias="onlineEvaluationConfigId")
    """The unique identifier of the deleted online evaluation configuration."""

    status: StatusDeleteOnlineEvaluationConfigResponseOrStr
    """The status of the online evaluation configuration deletion operation."""


class DeleteOnlineEvaluationConfigResponseDict(TypedDict):
    online_evaluation_config_arn: str
    online_evaluation_config_id: str
    status: StatusDeleteOnlineEvaluationConfigResponseOrStr
