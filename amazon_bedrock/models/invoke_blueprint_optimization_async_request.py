from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_tag import BedrockDataAutomationTag, BedrockDataAutomationTagDict
from .blueprint_optimization_object import BlueprintOptimizationObject, BlueprintOptimizationObjectDict
from .blueprint_optimization_output_configuration import (
    BlueprintOptimizationOutputConfiguration,
    BlueprintOptimizationOutputConfigurationDict,
)
from .blueprint_optimization_sample import BlueprintOptimizationSample, BlueprintOptimizationSampleDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict


class InvokeBlueprintOptimizationAsyncRequest(SdkBaseModel):
    blueprint: BlueprintOptimizationObject
    samples: list[BlueprintOptimizationSample]
    """List of Blueprint Optimization Samples"""

    output_configuration: BlueprintOptimizationOutputConfiguration = Field(alias="outputConfiguration")
    data_automation_profile_arn: str = Field(alias="dataAutomationProfileArn")
    """Data automation profile ARN"""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="encryptionConfiguration")
    tags: Optional[list[BedrockDataAutomationTag]] = UNSET
    """List of tags."""


class InvokeBlueprintOptimizationAsyncRequestDict(TypedDict):
    blueprint: BlueprintOptimizationObjectDict
    samples: list[BlueprintOptimizationSampleDict]
    output_configuration: BlueprintOptimizationOutputConfigurationDict
    data_automation_profile_arn: str
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    tags: NotRequired[list[BedrockDataAutomationTagDict]]
