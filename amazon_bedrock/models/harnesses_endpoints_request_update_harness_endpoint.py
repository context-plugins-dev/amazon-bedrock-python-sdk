from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessesEndpointsRequestUpdateHarnessEndpoint(SdkBaseModel):
    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")
    """The harness version that the endpoint points to. If not specified, the existing value is retained."""

    description: Optional[str] = UNSET
    """A description of the endpoint. If not specified, the existing value is retained."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""


class HarnessesEndpointsRequestUpdateHarnessEndpointDict(TypedDict):
    target_version: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
