from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApiKeyCredentialProviderItem(SdkBaseModel):
    name: str
    """The name of the API key credential provider."""

    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the API key credential provider."""

    created_time: str = Field(alias="createdTime")
    """The timestamp when the API key credential provider was created."""

    last_updated_time: str = Field(alias="lastUpdatedTime")
    """The timestamp when the API key credential provider was last updated."""


class ApiKeyCredentialProviderItemDict(TypedDict):
    name: str
    credential_provider_arn: str
    created_time: str
    last_updated_time: str
