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
from .bedrock_data_automation_runtime_input_configuration import (
    BedrockDataAutomationRuntimeInputConfiguration,
    BedrockDataAutomationRuntimeInputConfigurationDict,
)
from .bedrock_data_automation_runtime_output_configuration import (
    BedrockDataAutomationRuntimeOutputConfiguration,
    BedrockDataAutomationRuntimeOutputConfigurationDict,
)
from .bedrock_data_automation_runtime_tag import BedrockDataAutomationRuntimeTag, BedrockDataAutomationRuntimeTagDict
from .data_automation_configuration import DataAutomationConfiguration, DataAutomationConfigurationDict
from .notification_configuration import NotificationConfiguration, NotificationConfigurationDict


class InvokeDataAutomationAsyncRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Idempotency token."""

    input_configuration: BedrockDataAutomationRuntimeInputConfiguration = Field(alias="inputConfiguration")
    output_configuration: BedrockDataAutomationRuntimeOutputConfiguration = Field(alias="outputConfiguration")
    data_automation_configuration: Optional[DataAutomationConfiguration] = Field(
        default=UNSET, alias="dataAutomationConfiguration"
    )
    encryption_configuration: Optional[BedrockDataAutomationRuntimeEncryptionConfiguration] = Field(
        default=UNSET, alias="encryptionConfiguration"
    )
    notification_configuration: Optional[NotificationConfiguration] = Field(
        default=UNSET, alias="notificationConfiguration"
    )
    blueprints: Optional[list[BedrockDataAutomationRuntimeBlueprint]] = UNSET
    """Blueprint list."""

    data_automation_profile_arn: str = Field(alias="dataAutomationProfileArn")
    """Data automation profile ARN"""

    tags: Optional[list[BedrockDataAutomationRuntimeTag]] = UNSET
    """List of tags."""


class InvokeDataAutomationAsyncRequestDict(TypedDict):
    client_token: NotRequired[str]
    input_configuration: BedrockDataAutomationRuntimeInputConfigurationDict
    output_configuration: BedrockDataAutomationRuntimeOutputConfigurationDict
    data_automation_configuration: NotRequired[DataAutomationConfigurationDict]
    encryption_configuration: NotRequired[BedrockDataAutomationRuntimeEncryptionConfigurationDict]
    notification_configuration: NotRequired[NotificationConfigurationDict]
    blueprints: NotRequired[list[BedrockDataAutomationRuntimeBlueprintDict]]
    data_automation_profile_arn: str
    tags: NotRequired[list[BedrockDataAutomationRuntimeTagDict]]
