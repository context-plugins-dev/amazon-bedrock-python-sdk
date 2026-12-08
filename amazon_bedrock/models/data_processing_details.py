from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_data_processing_details import StatusDataProcessingDetailsOrStr


class DataProcessingDetails(SdkBaseModel):
    status: Optional[StatusDataProcessingDetailsOrStr] = UNSET
    """The status of the data processing sub-task of the job."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The start time of the data processing sub-task of the job."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """The latest update to the data processing sub-task of the job."""


class DataProcessingDetailsDict(TypedDict):
    status: NotRequired[StatusDataProcessingDetailsOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
