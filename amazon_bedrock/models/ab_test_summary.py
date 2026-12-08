from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_status import ExecutionStatusOrStr
from .enums.status import StatusOrStr


class AbTestSummary(SdkBaseModel):
    ab_test_id: str = Field(alias="abTestId")
    """The unique identifier of the A/B test."""

    ab_test_arn: str = Field(alias="abTestArn")
    """The Amazon Resource Name (ARN) of the A/B test."""

    name: str
    """The name of the A/B test."""

    status: StatusOrStr
    """The current status of the A/B test."""

    execution_status: ExecutionStatusOrStr = Field(alias="executionStatus")
    """The execution status of the A/B test."""

    description: Optional[str] = UNSET
    """The description of the A/B test."""

    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway used for traffic splitting."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the A/B test was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the A/B test was last updated."""


class AbTestSummaryDict(TypedDict):
    ab_test_id: str
    ab_test_arn: str
    name: str
    status: StatusOrStr
    execution_status: ExecutionStatusOrStr
    description: NotRequired[str]
    gateway_arn: NotRequired[str]
    created_at: str
    updated_at: str
