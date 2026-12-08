from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GuardrailConfigurationWithArn(SdkBaseModel):
    guardrail_identifier: str = Field(alias="guardrailIdentifier")
    """The unique identifier for the guardrail."""

    guardrail_version: str = Field(alias="guardrailVersion")
    """The version of the guardrail."""


class GuardrailConfigurationWithArnDict(TypedDict):
    guardrail_identifier: str
    guardrail_version: str
