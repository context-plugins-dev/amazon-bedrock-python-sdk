from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_runtime_blueprint import (
    BedrockDataAutomationRuntimeBlueprint,
    BedrockDataAutomationRuntimeBlueprintDict,
)
from .bedrock_data_automation_runtime_encryption_configuration import (
    BedrockDataAutomationRuntimeEncryptionConfiguration,
    BedrockDataAutomationRuntimeEncryptionConfigurationDict,
)
from .bedrock_data_automation_runtime_output_configuration import (
    BedrockDataAutomationRuntimeOutputConfiguration,
    BedrockDataAutomationRuntimeOutputConfigurationDict,
)
from .data_automation_configuration import DataAutomationConfiguration, DataAutomationConfigurationDict
from .sync_input_configuration import SyncInputConfiguration, SyncInputConfigurationDict


class InvokeDataAutomationRequest(SdkBaseModel):
    input_configuration: SyncInputConfiguration = Field(alias="inputConfiguration")
    data_automation_configuration: Optional[DataAutomationConfiguration] = Field(
        default=UNSET, alias="dataAutomationConfiguration"
    )
    blueprints: Optional[list[BedrockDataAutomationRuntimeBlueprint]] = UNSET
    """Blueprint list."""

    data_automation_profile_arn: str = Field(alias="dataAutomationProfileArn")
    """Data automation profile ARN"""

    encryption_configuration: Optional[BedrockDataAutomationRuntimeEncryptionConfiguration] = Field(
        default=UNSET, alias="encryptionConfiguration"
    )
    output_configuration: Optional[BedrockDataAutomationRuntimeOutputConfiguration] = Field(
        default=UNSET, alias="outputConfiguration"
    )


class InvokeDataAutomationRequestDict(TypedDict):
    input_configuration: SyncInputConfigurationDict
    data_automation_configuration: NotRequired[DataAutomationConfigurationDict]
    blueprints: NotRequired[list[BedrockDataAutomationRuntimeBlueprintDict]]
    data_automation_profile_arn: str
    encryption_configuration: NotRequired[BedrockDataAutomationRuntimeEncryptionConfigurationDict]
    output_configuration: NotRequired[BedrockDataAutomationRuntimeOutputConfigurationDict]
