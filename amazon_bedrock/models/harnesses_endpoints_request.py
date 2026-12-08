from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessesEndpointsRequest(SdkBaseModel):
    endpoint_name: str = Field(alias="endpointName")
    """The name of the endpoint. Must start with a letter and contain only alphanumeric characters and underscores."""

    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")
    """The harness version that the endpoint points to and serves invocations from."""

    description: Optional[str] = UNSET
    """A description of the endpoint."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags to apply to the endpoint resource."""


class HarnessesEndpointsRequestDict(TypedDict):
    endpoint_name: str
    target_version: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
