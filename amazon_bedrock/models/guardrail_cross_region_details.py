from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailCrossRegionDetails(SdkBaseModel):
    guardrail_profile_id: Optional[str] = Field(default=UNSET, alias="guardrailProfileId")
    """The ID of the guardrail profile that your guardrail is using. Profile availability depends on your current Amazon
    Web Services Region. For more information, see the Amazon Bedrock User Guide."""

    guardrail_profile_arn: Optional[str] = Field(default=UNSET, alias="guardrailProfileArn")
    """The Amazon Resource Name (ARN) of the guardrail profile that you're using with your guardrail."""


class GuardrailCrossRegionDetailsDict(TypedDict):
    guardrail_profile_id: NotRequired[str]
    guardrail_profile_arn: NotRequired[str]
