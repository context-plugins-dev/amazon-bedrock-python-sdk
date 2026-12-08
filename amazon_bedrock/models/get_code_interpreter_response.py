from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .certificate import Certificate, CertificateDict
from .code_interpreter_network_configuration import (
    CodeInterpreterNetworkConfiguration,
    CodeInterpreterNetworkConfigurationDict,
)
from .enums.status_amazon_bedrock_code_interpreters_api import StatusAmazonBedrockCodeInterpretersApiOrStr
from .tools_file_system_configuration import ToolsFileSystemConfiguration, ToolsFileSystemConfigurationDict


class GetCodeInterpreterResponse(SdkBaseModel):
    code_interpreter_id: str = Field(alias="codeInterpreterId")
    """The unique identifier of the code interpreter."""

    code_interpreter_arn: str = Field(alias="codeInterpreterArn")
    """The Amazon Resource Name (ARN) of the code interpreter."""

    name: str
    """The name of the code interpreter."""

    description: Optional[str] = UNSET
    """The description of the code interpreter."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The IAM role ARN that provides permissions for the code interpreter."""

    network_configuration: CodeInterpreterNetworkConfiguration = Field(alias="networkConfiguration")
    status: StatusAmazonBedrockCodeInterpretersApiOrStr
    """The current status of the code interpreter."""

    certificates: Optional[list[Certificate]] = UNSET
    """The list of certificates configured for the code interpreter."""

    filesystem_configurations: Optional[list[ToolsFileSystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The file system configurations mounted into the code interpreter. Each entry describes an access point and its
    mount path."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for failure if the code interpreter is in a failed state."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the code interpreter was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the code interpreter was last updated."""


class GetCodeInterpreterResponseDict(TypedDict):
    code_interpreter_id: str
    code_interpreter_arn: str
    name: str
    description: NotRequired[str]
    execution_role_arn: NotRequired[str]
    network_configuration: CodeInterpreterNetworkConfigurationDict
    status: StatusAmazonBedrockCodeInterpretersApiOrStr
    certificates: NotRequired[list[CertificateDict]]
    filesystem_configurations: NotRequired[list[ToolsFileSystemConfigurationDict]]
    failure_reason: NotRequired[str]
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
