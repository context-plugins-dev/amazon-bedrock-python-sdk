from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.execution_status import ExecutionStatusOrStr
from .enums.status_variant_wxsnwb import StatusVariantWxsnwbOrStr


class UpdateAbTestResponse(SdkBaseModel):
    ab_test_id: str = Field(alias="abTestId")
    """The unique identifier of the updated A/B test."""

    ab_test_arn: str = Field(alias="abTestArn")
    """The Amazon Resource Name (ARN) of the updated A/B test."""

    status: StatusVariantWxsnwbOrStr
    """The status of the A/B test."""

    execution_status: ExecutionStatusOrStr = Field(alias="executionStatus")
    """The execution status of the A/B test."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the A/B test was updated."""


class UpdateAbTestResponseDict(TypedDict):
    ab_test_id: str
    ab_test_arn: str
    status: StatusVariantWxsnwbOrStr
    execution_status: ExecutionStatusOrStr
    updated_at: str
