from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_ab_test_response import StatusDeleteAbTestResponseOrStr


class DeleteAbTestResponse(SdkBaseModel):
    ab_test_id: str = Field(alias="abTestId")
    """The unique identifier of the deleted A/B test."""

    ab_test_arn: str = Field(alias="abTestArn")
    """The Amazon Resource Name (ARN) of the deleted A/B test."""

    status: StatusDeleteAbTestResponseOrStr
    """The status of the A/B test deletion operation."""


class DeleteAbTestResponseDict(TypedDict):
    ab_test_id: str
    ab_test_arn: str
    status: StatusDeleteAbTestResponseOrStr
