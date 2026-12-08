from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_validation_details import StatusValidationDetailsOrStr


class ValidationDetails(SdkBaseModel):
    status: Optional[StatusValidationDetailsOrStr] = UNSET
    """The status of the validation sub-task of the job."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTime")
    """The start time of the validation sub-task of the job."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """The latest update to the validation sub-task of the job."""


class ValidationDetailsDict(TypedDict):
    status: NotRequired[StatusValidationDetailsOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
