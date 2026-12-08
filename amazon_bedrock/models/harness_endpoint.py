from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_endpoints_api import StatusAmazonBedrockEndpointsApiOrStr


class HarnessEndpoint(SdkBaseModel):
    harness_id: str = Field(alias="harnessId")
    """The ID of the harness that the endpoint belongs to."""

    harness_name: str = Field(alias="harnessName")
    """The name of the harness that the endpoint belongs to."""

    endpoint_name: str = Field(alias="endpointName")
    """The name of the endpoint."""

    arn: str
    """The ARN of the endpoint."""

    status: StatusAmazonBedrockEndpointsApiOrStr
    """The status of the endpoint."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the endpoint was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the endpoint was last updated."""

    live_version: Optional[str] = Field(default=UNSET, alias="liveVersion")
    """The harness version that the endpoint is currently serving."""

    target_version: Optional[str] = Field(default=UNSET, alias="targetVersion")
    """The harness version that the endpoint points to. While an update is in progress, this can differ from the live
    version until the endpoint finishes transitioning."""

    description: Optional[str] = UNSET
    """The description of the endpoint."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason the endpoint's last create or update operation failed."""


class HarnessEndpointDict(TypedDict):
    harness_id: str
    harness_name: str
    endpoint_name: str
    arn: str
    status: StatusAmazonBedrockEndpointsApiOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    live_version: NotRequired[str]
    target_version: NotRequired[str]
    description: NotRequired[str]
    failure_reason: NotRequired[str]
