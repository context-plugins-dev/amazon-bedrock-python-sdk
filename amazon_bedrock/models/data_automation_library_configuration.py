from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_automation_library_item import DataAutomationLibraryItem, DataAutomationLibraryItemDict


class DataAutomationLibraryConfiguration(SdkBaseModel):
    libraries: Optional[list[DataAutomationLibraryItem]] = UNSET


class DataAutomationLibraryConfigurationDict(TypedDict):
    libraries: NotRequired[list[DataAutomationLibraryItemDict]]
