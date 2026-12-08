from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class CreateGuardrailResponse(SdkBaseModel):
    guardrail_id: str = Field(alias="guardrailId")
    """The unique identifier of the guardrail that was created."""

    guardrail_arn: str = Field(alias="guardrailArn")
    """The ARN of the guardrail."""

    version: str
    """The version of the guardrail that was created. This value will always be DRAFT."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the guardrail was created."""


class CreateGuardrailResponseDict(TypedDict):
    guardrail_id: str
    guardrail_arn: str
    version: str
    created_at: RFC3339DateTime
