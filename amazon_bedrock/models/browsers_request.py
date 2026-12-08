from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_browser_enterprise_policy import (
    BedrockAgentcoreControlBrowserEnterprisePolicy,
    BedrockAgentcoreControlBrowserEnterprisePolicyDict,
)
from .browser_network_configuration import BrowserNetworkConfiguration, BrowserNetworkConfigurationDict
from .browser_signing_config_input import BrowserSigningConfigInput, BrowserSigningConfigInputDict
from .certificate import Certificate, CertificateDict
from .recording_config import RecordingConfig, RecordingConfigDict
from .tools_file_system_configuration import ToolsFileSystemConfiguration, ToolsFileSystemConfigurationDict


class BrowsersRequest(SdkBaseModel):
    name: str
    """The name of the browser. The name must be unique within your account."""

    description: Optional[str] = UNSET
    """The description of the browser."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that provides permissions for the browser to access Amazon Web
    Services services."""

    network_configuration: BrowserNetworkConfiguration = Field(alias="networkConfiguration")
    recording: Optional[RecordingConfig] = UNSET
    browser_signing: Optional[BrowserSigningConfigInput] = Field(default=UNSET, alias="browserSigning")
    enterprise_policies: Optional[list[BedrockAgentcoreControlBrowserEnterprisePolicy]] = Field(
        default=UNSET, alias="enterprisePolicies"
    )
    """A list of enterprise policy files for the browser."""

    certificates: Optional[list[Certificate]] = UNSET
    """A list of certificates to install in the browser."""

    filesystem_configurations: Optional[list[ToolsFileSystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The file system configurations to mount into the browser. Use these configurations to mount your own Amazon
    Simple Storage Service (Amazon S3) Files or Amazon Elastic File System (Amazon EFS) access points. Your sessions can
    then access your data. If you don't specify this field, no file systems are mounted."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock AgentCore ignores the request but does not return an error."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the browser. Tags enable you to categorize your resources in different
    ways, for example, by purpose, owner, or environment."""


class BrowsersRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    execution_role_arn: NotRequired[str]
    network_configuration: BrowserNetworkConfigurationDict
    recording: NotRequired[RecordingConfigDict]
    browser_signing: NotRequired[BrowserSigningConfigInputDict]
    enterprise_policies: NotRequired[list[BedrockAgentcoreControlBrowserEnterprisePolicyDict]]
    certificates: NotRequired[list[CertificateDict]]
    filesystem_configurations: NotRequired[list[ToolsFileSystemConfigurationDict]]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
