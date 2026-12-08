from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_library import DataAutomationLibrary, DataAutomationLibraryDict


class GetDataAutomationLibraryResponse(SdkBaseModel):
    library: Optional[DataAutomationLibrary] = UNSET


class GetDataAutomationLibraryResponseDict(TypedDict):
    library: NotRequired[DataAutomationLibraryDict]
