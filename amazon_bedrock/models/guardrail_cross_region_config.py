from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GuardrailCrossRegionConfig(SdkBaseModel):
    guardrail_profile_identifier: str = Field(alias="guardrailProfileIdentifier")
    """The ID or Amazon Resource Name (ARN) of the guardrail profile that your guardrail is using. Guardrail profile
    availability depends on your current Amazon Web Services Region. For more information, see the Amazon Bedrock User
    Guide."""


class GuardrailCrossRegionConfigDict(TypedDict):
    guardrail_profile_identifier: str
