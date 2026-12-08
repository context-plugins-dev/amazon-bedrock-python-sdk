from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DataAutomationLibraryItem(SdkBaseModel):
    library_arn: str = Field(alias="libraryArn")


class DataAutomationLibraryItemDict(TypedDict):
    library_arn: str
