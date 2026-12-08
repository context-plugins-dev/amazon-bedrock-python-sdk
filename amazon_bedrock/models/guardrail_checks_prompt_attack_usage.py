from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GuardrailChecksPromptAttackUsage(SdkBaseModel):
    text_units: int = Field(alias="textUnits")
    """The number of text units consumed by the prompt attack check."""


class GuardrailChecksPromptAttackUsageDict(TypedDict):
    text_units: int
