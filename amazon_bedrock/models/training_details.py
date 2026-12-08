from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_training_details import StatusTrainingDetailsOrStr


class TrainingDetails(SdkBaseModel):
    status: Optional[StatusTrainingDetailsOrStr] = UNSET
    """The status of the training sub-task of the job."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The start time of the training sub-task of the job."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """The latest update to the training sub-task of the job."""


class TrainingDetailsDict(TypedDict):
    status: NotRequired[StatusTrainingDetailsOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
