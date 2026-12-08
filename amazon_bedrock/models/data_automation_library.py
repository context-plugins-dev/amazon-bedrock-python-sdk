from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .entity_type_info import EntityTypeInfo, EntityTypeInfoDict
from .enums.status_amazon_bedrock_data_automation_libraries_api import (
    StatusAmazonBedrockDataAutomationLibrariesApiOrStr,
)


class DataAutomationLibrary(SdkBaseModel):
    library_arn: str = Field(alias="libraryArn")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    library_name: str = Field(alias="libraryName")
    library_description: Optional[str] = Field(default=UNSET, alias="libraryDescription")
    status: StatusAmazonBedrockDataAutomationLibrariesApiOrStr
    entity_types: Optional[list[EntityTypeInfo]] = Field(default=UNSET, alias="entityTypes")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    kms_encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="kmsEncryptionContext")


class DataAutomationLibraryDict(TypedDict):
    library_arn: str
    creation_time: RFC3339DateTime
    library_name: str
    library_description: NotRequired[str]
    status: StatusAmazonBedrockDataAutomationLibrariesApiOrStr
    entity_types: NotRequired[list[EntityTypeInfoDict]]
    kms_key_id: NotRequired[str]
    kms_encryption_context: NotRequired[dict[str, str]]
