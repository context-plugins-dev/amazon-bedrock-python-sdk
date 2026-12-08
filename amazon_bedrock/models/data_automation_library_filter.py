from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataAutomationLibraryFilter(SdkBaseModel):
    library_arn: str = Field(alias="libraryArn")


class DataAutomationLibraryFilterDict(TypedDict):
    library_arn: str
