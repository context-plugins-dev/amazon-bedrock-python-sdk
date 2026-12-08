from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict
from .code_interpreter_network_configuration import (
    CodeInterpreterNetworkConfiguration,
    CodeInterpreterNetworkConfigurationDict,
)
from .tools_file_system_configuration import ToolsFileSystemConfiguration, ToolsFileSystemConfigurationDict


class CodeInterpretersRequest(SdkBaseModel):
    name: str
    """The name of the code interpreter. The name must be unique within your account."""

    description: Optional[str] = UNSET
    """The description of the code interpreter."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that provides permissions for the code interpreter to access
    Amazon Web Services services."""

    network_configuration: CodeInterpreterNetworkConfiguration = Field(alias="networkConfiguration")
    certificates: Optional[list[Certificate]] = UNSET
    """A list of certificates to install in the code interpreter."""

    filesystem_configurations: Optional[list[ToolsFileSystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The file system configurations to mount into the code interpreter. Use these configurations to mount your own
    Amazon Simple Storage Service (Amazon S3) Files or Amazon Elastic File System (Amazon EFS) access points. Your
    sessions can then access your data. If you don't specify this field, no file systems are mounted."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon Bedrock AgentCore ignores the request but does not return an error."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the code interpreter. Tags enable you to categorize your resources in
    different ways, for example, by purpose, owner, or environment."""


class CodeInterpretersRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    execution_role_arn: NotRequired[str]
    network_configuration: CodeInterpreterNetworkConfigurationDict
    certificates: NotRequired[list[CertificateDict]]
    filesystem_configurations: NotRequired[list[ToolsFileSystemConfigurationDict]]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
