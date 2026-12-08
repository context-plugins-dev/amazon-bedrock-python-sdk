from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.update_status import UpdateStatusOrStr


class CustomModelDeploymentUpdateDetails(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """ARN of the new custom model being deployed as part of the update."""

    update_status: UpdateStatusOrStr = Field(alias="updateStatus")
    """Current status of the deployment update."""


class CustomModelDeploymentUpdateDetailsDict(TypedDict):
    model_arn: str
    update_status: UpdateStatusOrStr
