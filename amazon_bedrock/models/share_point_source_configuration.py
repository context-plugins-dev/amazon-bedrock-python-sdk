from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auth_type_share_point_source_configuration import AuthTypeSharePointSourceConfigurationOrStr


class SharePointSourceConfiguration(SdkBaseModel):
    tenant_id: Optional[str] = Field(default=UNSET, alias="tenantId")
    """The identifier of your Microsoft 365 tenant."""

    domain: str
    """The domain of your SharePoint instance or site URL/URLs."""

    site_urls: list[str] = Field(alias="siteUrls")
    """A list of one or more SharePoint site URLs."""

    host_type: Literal["ONLINE"] = Field(default="ONLINE", alias="hostType")
    """The supported host type, whether online/cloud or server/on-premises."""

    auth_type: AuthTypeSharePointSourceConfigurationOrStr = Field(alias="authType")
    """The supported authentication type to authenticate and connect to your SharePoint site/sites."""

    credentials_secret_arn: str = Field(alias="credentialsSecretArn")
    """The Amazon Resource Name of an Secrets Manager secret that stores your authentication credentials for your
    SharePoint site/sites. For more information on the key-value pairs that must be included in your secret, depending
    on your authentication type, see SharePoint connection configuration."""


class SharePointSourceConfigurationDict(TypedDict):
    tenant_id: NotRequired[str]
    domain: str
    site_urls: list[str]
    host_type: Literal["ONLINE"]
    auth_type: AuthTypeSharePointSourceConfigurationOrStr
    credentials_secret_arn: str
