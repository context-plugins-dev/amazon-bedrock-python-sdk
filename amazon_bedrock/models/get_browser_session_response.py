from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .browser_enterprise_policy import BrowserEnterprisePolicy, BrowserEnterprisePolicyDict
from .browser_extension import BrowserExtension, BrowserExtensionDict
from .browser_profile_configuration import BrowserProfileConfiguration, BrowserProfileConfigurationDict
from .browser_session_stream import BrowserSessionStream, BrowserSessionStreamDict
from .certificate import Certificate, CertificateDict
from .enums.status_ready import StatusReadyOrStr
from .proxy_configuration import ProxyConfiguration, ProxyConfigurationDict
from .tools_file_system_configuration import ToolsFileSystemConfiguration, ToolsFileSystemConfigurationDict
from .view_port import ViewPort, ViewPortDict


class GetBrowserSessionResponse(SdkBaseModel):
    browser_identifier: str = Field(alias="browserIdentifier")
    """The identifier of the browser."""

    session_id: str = Field(alias="sessionId")
    """The identifier of the browser session."""

    name: Optional[str] = UNSET
    """The name of the browser session."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the browser session was created."""

    view_port: Optional[ViewPort] = Field(default=UNSET, alias="viewPort")
    extensions: Optional[list[BrowserExtension]] = UNSET
    """The list of browser extensions that are configured in the browser session."""

    enterprise_policies: Optional[list[BrowserEnterprisePolicy]] = Field(default=UNSET, alias="enterprisePolicies")
    """A list of files containing enterprise policies for the browser session."""

    profile_configuration: Optional[BrowserProfileConfiguration] = Field(default=UNSET, alias="profileConfiguration")
    session_timeout_seconds: Optional[int] = Field(default=UNSET, alias="sessionTimeoutSeconds")
    """The timeout period for the browser session in seconds."""

    status: Optional[StatusReadyOrStr] = UNSET
    """The current status of the browser session. Possible values include ACTIVE, STOPPING, and STOPPED."""

    streams: Optional[BrowserSessionStream] = UNSET
    proxy_configuration: Optional[ProxyConfiguration] = Field(default=UNSET, alias="proxyConfiguration")
    certificates: Optional[list[Certificate]] = UNSET
    """The list of certificates installed in the browser session."""

    filesystem_configurations: Optional[list[ToolsFileSystemConfiguration]] = Field(
        default=UNSET, alias="filesystemConfigurations"
    )
    """The file system configurations for the browser session. Each entry describes an access point and its mount
    path."""

    session_replay_artifact: Optional[str] = Field(default=UNSET, alias="sessionReplayArtifact")
    """The artifact containing the session replay information."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time at which the browser session was last updated."""


class GetBrowserSessionResponseDict(TypedDict):
    browser_identifier: str
    session_id: str
    name: NotRequired[str]
    created_at: RFC3339DateTime
    view_port: NotRequired[ViewPortDict]
    extensions: NotRequired[list[BrowserExtensionDict]]
    enterprise_policies: NotRequired[list[BrowserEnterprisePolicyDict]]
    profile_configuration: NotRequired[BrowserProfileConfigurationDict]
    session_timeout_seconds: NotRequired[int]
    status: NotRequired[StatusReadyOrStr]
    streams: NotRequired[BrowserSessionStreamDict]
    proxy_configuration: NotRequired[ProxyConfigurationDict]
    certificates: NotRequired[list[CertificateDict]]
    filesystem_configurations: NotRequired[list[ToolsFileSystemConfigurationDict]]
    session_replay_artifact: NotRequired[str]
    last_updated_at: NotRequired[RFC3339DateTime]
