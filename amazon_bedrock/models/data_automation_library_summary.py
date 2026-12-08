from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DataAutomationLibrarySummary(SdkBaseModel):
    library_arn: str = Field(alias="libraryArn")
    library_name: Optional[str] = Field(default=UNSET, alias="libraryName")
    creation_time: RFC3339DateTime = Field(alias="creationTime")


class DataAutomationLibrarySummaryDict(TypedDict):
    library_arn: str
    library_name: NotRequired[str]
    creation_time: RFC3339DateTime
