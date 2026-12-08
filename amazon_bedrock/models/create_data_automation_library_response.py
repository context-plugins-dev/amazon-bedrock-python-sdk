from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_data_automation_libraries_api import (
    StatusAmazonBedrockDataAutomationLibrariesApiOrStr,
)


class CreateDataAutomationLibraryResponse(SdkBaseModel):
    library_arn: Optional[str] = Field(default=UNSET, alias="libraryArn")
    status: Optional[StatusAmazonBedrockDataAutomationLibrariesApiOrStr] = UNSET


class CreateDataAutomationLibraryResponseDict(TypedDict):
    library_arn: NotRequired[str]
    status: NotRequired[StatusAmazonBedrockDataAutomationLibrariesApiOrStr]
