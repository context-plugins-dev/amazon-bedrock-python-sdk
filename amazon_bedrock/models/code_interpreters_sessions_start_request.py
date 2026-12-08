from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict
from .tools_file_system_configuration import ToolsFileSystemConfiguration, ToolsFileSystemConfigurationDict


class CodeInterpretersSessionsStartRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the code interpreter session. This name helps you identify and manage the session. The name does not
    need to be unique."""

    session_timeout_seconds: Optional[int] = Field(default=UNSET, alias="sessionTimeoutSeconds")
    """The duration in seconds (time-to-live) after which the session automatically terminates, regardless of ongoing
    activity. Defaults to 900 seconds (15 minutes). Recommended minimum: 60 seconds. Maximum allowed: 28,800 seconds (8
    hours)."""

    certificates: Optional[list[Certificate]] = UNSET
    """A list of certificates to install in the code interpreter session."""

    filesystem_configurations: Optional[list[ToolsFileSystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The file system configurations to mount into the code interpreter session. Use these configurations to mount your
    own Amazon Simple Storage Service (Amazon S3) Files or Amazon Elastic File System (Amazon EFS) access points. Your
    session can then read and write your data. If you don't specify this field, no additional file systems are
    mounted."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock AgentCore ignores the request, but does not return an error. This
    parameter helps prevent the creation of duplicate sessions if there are temporary network issues."""


class CodeInterpretersSessionsStartRequestDict(TypedDict):
    name: NotRequired[str]
    session_timeout_seconds: NotRequired[int]
    certificates: NotRequired[list[CertificateDict]]
    filesystem_configurations: NotRequired[list[ToolsFileSystemConfigurationDict]]
    client_token: NotRequired[str]
