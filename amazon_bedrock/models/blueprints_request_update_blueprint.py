from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .enums.blueprint_stage import BlueprintStageOrStr


class BlueprintsRequestUpdateBlueprint(SdkBaseModel):
    schema_value: str = Field(alias="schema")
    blueprint_stage: Optional[BlueprintStageOrStr] = Field(default=UNSET, alias="blueprintStage")
    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")


class BlueprintsRequestUpdateBlueprintDict(TypedDict):
    schema_value: str
    blueprint_stage: NotRequired[BlueprintStageOrStr]
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
