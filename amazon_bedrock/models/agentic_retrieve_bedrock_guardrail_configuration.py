from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgenticRetrieveBedrockGuardrailConfiguration(SdkBaseModel):
    guardrail_id: str = Field(alias="guardrailId")
    """The unique identifier of the guardrail."""

    guardrail_version: str = Field(alias="guardrailVersion")
    """The version of the guardrail to use."""


class AgenticRetrieveBedrockGuardrailConfigurationDict(TypedDict):
    guardrail_id: str
    guardrail_version: str
