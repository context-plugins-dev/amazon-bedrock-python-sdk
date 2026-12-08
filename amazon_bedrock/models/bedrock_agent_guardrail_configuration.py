from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentGuardrailConfiguration(SdkBaseModel):
    guardrail_identifier: Optional[str] = Field(default=UNSET, alias="guardrailIdentifier")
    """The unique identifier of the guardrail."""

    guardrail_version: Optional[str] = Field(default=UNSET, alias="guardrailVersion")
    """The version of the guardrail."""


class BedrockAgentGuardrailConfigurationDict(TypedDict):
    guardrail_identifier: NotRequired[str]
    guardrail_version: NotRequired[str]
