from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_status_variant_ghrmej import ExecutionStatusVariantGhrmejOrStr
from .enums.status_variant_wxsnwb import StatusVariantWxsnwbOrStr


class CreateAbTestResponse(SdkBaseModel):
    ab_test_id: str = Field(alias="abTestId")
    """The unique identifier of the created A/B test."""

    ab_test_arn: str = Field(alias="abTestArn")
    """The Amazon Resource Name (ARN) of the created A/B test."""

    name: Optional[str] = UNSET
    """The name of the A/B test."""

    status: StatusVariantWxsnwbOrStr
    """The status of the A/B test."""

    execution_status: ExecutionStatusVariantGhrmejOrStr = Field(alias="executionStatus")
    """The execution status indicating whether the A/B test is currently running."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the A/B test was created."""


class CreateAbTestResponseDict(TypedDict):
    ab_test_id: str
    ab_test_arn: str
    name: NotRequired[str]
    status: StatusVariantWxsnwbOrStr
    execution_status: ExecutionStatusVariantGhrmejOrStr
    created_at: str
