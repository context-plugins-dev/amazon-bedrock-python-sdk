from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_guardrails_api import StatusAmazonBedrockGuardrailsApiOrStr
from .guardrail_cross_region_details import GuardrailCrossRegionDetails, GuardrailCrossRegionDetailsDict


class GuardrailSummary(SdkBaseModel):
    id: str
    """The unique identifier of the guardrail."""

    arn: str
    """The ARN of the guardrail."""

    status: StatusAmazonBedrockGuardrailsApiOrStr
    """The status of the guardrail."""

    name: str
    """The name of the guardrail."""

    description: Optional[str] = UNSET
    """A description of the guardrail."""

    version: str
    """The version of the guardrail."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time at which the guardrail was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time at which the guardrail was last updated."""

    cross_region_details: Optional[GuardrailCrossRegionDetails] = Field(default=UNSET, alias="crossRegionDetails")


class GuardrailSummaryDict(TypedDict):
    id: str
    arn: str
    status: StatusAmazonBedrockGuardrailsApiOrStr
    name: str
    description: NotRequired[str]
    version: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    cross_region_details: NotRequired[GuardrailCrossRegionDetailsDict]
