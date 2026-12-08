from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bedrock_agentcore_control_browser_enterprise_policy import (
    BedrockAgentcoreControlBrowserEnterprisePolicy,
    BedrockAgentcoreControlBrowserEnterprisePolicyDict,
)
from .browser_network_configuration import BrowserNetworkConfiguration, BrowserNetworkConfigurationDict
from .browser_signing_config_output import BrowserSigningConfigOutput, BrowserSigningConfigOutputDict
from .certificate import Certificate, CertificateDict
from .enums.status_amazon_bedrock_browsers_api import StatusAmazonBedrockBrowsersApiOrStr
from .recording_config import RecordingConfig, RecordingConfigDict
from .tools_file_system_configuration import ToolsFileSystemConfiguration, ToolsFileSystemConfigurationDict


class GetBrowserResponse(SdkBaseModel):
    browser_id: str = Field(alias="browserId")
    """The unique identifier of the browser."""

    browser_arn: str = Field(alias="browserArn")
    """The Amazon Resource Name (ARN) of the browser."""

    name: str
    """The name of the browser."""

    description: Optional[str] = UNSET
    """The description of the browser."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The IAM role ARN that provides permissions for the browser."""

    network_configuration: BrowserNetworkConfiguration = Field(alias="networkConfiguration")
    recording: Optional[RecordingConfig] = UNSET
    browser_signing: Optional[BrowserSigningConfigOutput] = Field(default=UNSET, alias="browserSigning")
    enterprise_policies: Optional[list[BedrockAgentcoreControlBrowserEnterprisePolicy]] = Field(
        default=UNSET, alias="enterprisePolicies"
    )
    """The list of enterprise policy files configured for the browser."""

    certificates: Optional[list[Certificate]] = UNSET
    """The list of certificates configured for the browser."""

    filesystem_configurations: Optional[list[ToolsFileSystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The file system configurations mounted into the browser. Each entry describes an access point and its mount
    path."""

    status: StatusAmazonBedrockBrowsersApiOrStr
    """The current status of the browser."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for failure if the browser is in a failed state."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the browser was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the browser was last updated."""


class GetBrowserResponseDict(TypedDict):
    browser_id: str
    browser_arn: str
    name: str
    description: NotRequired[str]
    execution_role_arn: NotRequired[str]
    network_configuration: BrowserNetworkConfigurationDict
    recording: NotRequired[RecordingConfigDict]
    browser_signing: NotRequired[BrowserSigningConfigOutputDict]
    enterprise_policies: NotRequired[list[BedrockAgentcoreControlBrowserEnterprisePolicyDict]]
    certificates: NotRequired[list[CertificateDict]]
    filesystem_configurations: NotRequired[list[ToolsFileSystemConfigurationDict]]
    status: StatusAmazonBedrockBrowsersApiOrStr
    failure_reason: NotRequired[str]
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
