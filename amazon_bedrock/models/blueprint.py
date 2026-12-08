from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .blueprint_optimization_sample import BlueprintOptimizationSample, BlueprintOptimizationSampleDict
from .enums.blueprint_stage import BlueprintStageOrStr
from .enums.type_amazon_bedrock_blueprints_api import TypeAmazonBedrockBlueprintsApiOrStr


class Blueprint(SdkBaseModel):
    blueprint_arn: str = Field(alias="blueprintArn")
    schema_value: str = Field(alias="schema")
    type_: TypeAmazonBedrockBlueprintsApiOrStr = Field(alias="type")
    creation_time: RFC3339DateTime = Field(alias="creationTime")
    last_modified_time: RFC3339DateTime = Field(alias="lastModifiedTime")
    blueprint_name: str = Field(alias="blueprintName")
    blueprint_version: Optional[str] = Field(default=UNSET, alias="blueprintVersion")
    blueprint_stage: Optional[BlueprintStageOrStr] = Field(default=UNSET, alias="blueprintStage")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    kms_encryption_context: Optional[dict[str, str]] = Field(default=UNSET, alias="kmsEncryptionContext")
    optimization_samples: Optional[list[BlueprintOptimizationSample]] = Field(
        default=UNSET, alias="optimizationSamples"
    )
    optimization_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="optimizationTime")


class BlueprintDict(TypedDict):
    blueprint_arn: str
    schema_value: str
    type_: TypeAmazonBedrockBlueprintsApiOrStr
    creation_time: RFC3339DateTime
    last_modified_time: RFC3339DateTime
    blueprint_name: str
    blueprint_version: NotRequired[str]
    blueprint_stage: NotRequired[BlueprintStageOrStr]
    kms_key_id: NotRequired[str]
    kms_encryption_context: NotRequired[dict[str, str]]
    optimization_samples: NotRequired[list[BlueprintOptimizationSampleDict]]
    optimization_time: NotRequired[RFC3339DateTime]
