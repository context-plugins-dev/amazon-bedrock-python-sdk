from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .certificate import Certificate, CertificateDict
from .enums.status_terminated import StatusTerminatedOrStr
from .tools_file_system_configuration import ToolsFileSystemConfiguration, ToolsFileSystemConfigurationDict


class GetCodeInterpreterSessionResponse(SdkBaseModel):
    code_interpreter_identifier: str = Field(alias="codeInterpreterIdentifier")
    """The identifier of the code interpreter."""

    session_id: str = Field(alias="sessionId")
    """The identifier of the code interpreter session."""

    name: Optional[str] = UNSET
    """The name of the code interpreter session."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the code interpreter session was created."""

    session_timeout_seconds: Optional[int] = Field(default=UNSET, alias="sessionTimeoutSeconds")
    """The timeout period for the code interpreter session in seconds."""

    status: Optional[StatusTerminatedOrStr] = UNSET
    """The current status of the code interpreter session. Possible values include ACTIVE, STOPPING, and STOPPED."""

    certificates: Optional[list[Certificate]] = UNSET
    """The list of certificates installed in the code interpreter session."""

    filesystem_configurations: Optional[list[ToolsFileSystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The file system configurations for the code interpreter session. Each entry describes an access point and its
    mount path."""


class GetCodeInterpreterSessionResponseDict(TypedDict):
    code_interpreter_identifier: str
    session_id: str
    name: NotRequired[str]
    created_at: RFC3339DateTime
    session_timeout_seconds: NotRequired[int]
    status: NotRequired[StatusTerminatedOrStr]
    certificates: NotRequired[list[CertificateDict]]
    filesystem_configurations: NotRequired[list[ToolsFileSystemConfigurationDict]]
