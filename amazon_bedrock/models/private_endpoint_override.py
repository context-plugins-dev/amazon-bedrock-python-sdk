from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .private_endpoint import PrivateEndpoint, PrivateEndpointDict


class PrivateEndpointOverride(SdkBaseModel):
    domain: str
    """The domain to override with a private endpoint."""

    private_endpoint: PrivateEndpoint = Field(alias="privateEndpoint")
    """Exactly one member is set."""


class PrivateEndpointOverrideDict(TypedDict):
    domain: str
    private_endpoint: PrivateEndpointDict
