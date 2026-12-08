from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_tag import BedrockDataAutomationTag, BedrockDataAutomationTagDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.blueprint_stage import BlueprintStageOrStr
from .enums.type_amazon_bedrock_blueprints_api import TypeAmazonBedrockBlueprintsApiOrStr


class BlueprintsRequest(SdkBaseModel):
    blueprint_name: str = Field(alias="blueprintName")
    type_: TypeAmazonBedrockBlueprintsApiOrStr = Field(alias="type")
    blueprint_stage: Optional[BlueprintStageOrStr] = Field(default=UNSET, alias="blueprintStage")
    schema_value: str = Field(alias="schema")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")
    tags: Optional[list[BedrockDataAutomationTag]] = UNSET


class BlueprintsRequestDict(TypedDict):
    blueprint_name: str
    type_: TypeAmazonBedrockBlueprintsApiOrStr
    blueprint_stage: NotRequired[BlueprintStageOrStr]
    schema_value: str
    client_token: NotRequired[str]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    tags: NotRequired[list[BedrockDataAutomationTagDict]]
