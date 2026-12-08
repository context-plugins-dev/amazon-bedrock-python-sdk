from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAutomationLibrariesRequestUpdateDataAutomationLibrary(SdkBaseModel):
    library_description: Optional[str] = Field(default=UNSET, alias="libraryDescription")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")


class DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict(TypedDict):
    library_description: NotRequired[str]
    client_token: NotRequired[str]
