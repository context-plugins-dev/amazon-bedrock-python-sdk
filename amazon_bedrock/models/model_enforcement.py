from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ModelEnforcement(SdkBaseModel):
    included_models: list[str] = Field(alias="includedModels")
    """Models to enforce the guardrail on."""

    excluded_models: list[str] = Field(alias="excludedModels")
    """Models to exclude from enforcement of the guardrail."""


class ModelEnforcementDict(TypedDict):
    included_models: list[str]
    excluded_models: list[str]
