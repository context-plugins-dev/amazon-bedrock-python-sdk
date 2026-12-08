from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_tag import BedrockDataAutomationTag, BedrockDataAutomationTagDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict


class DataAutomationLibrariesRequest(SdkBaseModel):
    library_name: str = Field(alias="libraryName")
    library_description: Optional[str] = Field(default=UNSET, alias="libraryDescription")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")
    tags: Optional[list[BedrockDataAutomationTag]] = UNSET


class DataAutomationLibrariesRequestDict(TypedDict):
    library_name: str
    library_description: NotRequired[str]
    client_token: NotRequired[str]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    tags: NotRequired[list[BedrockDataAutomationTagDict]]
