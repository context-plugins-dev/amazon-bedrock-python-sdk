from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GuardrailChecksSensitiveInformationUsage(SdkBaseModel):
    text_units: int = Field(alias="textUnits")
    """The number of text units consumed by the sensitive information check."""


class GuardrailChecksSensitiveInformationUsageDict(TypedDict):
    text_units: int
