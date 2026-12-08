from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class UpdateGuardrailResponse(SdkBaseModel):
    guardrail_id: str = Field(alias="guardrailId")
    """The unique identifier of the guardrail"""

    guardrail_arn: str = Field(alias="guardrailArn")
    """The ARN of the guardrail."""

    version: str
    """The version of the guardrail."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time at which the guardrail was updated."""


class UpdateGuardrailResponseDict(TypedDict):
    guardrail_id: str
    guardrail_arn: str
    version: str
    updated_at: RFC3339DateTime
