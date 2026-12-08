from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .static_override import StaticOverride, StaticOverrideDict
from .weighted_override import WeightedOverride, WeightedOverrideDict


class ConfigurationBundleAction(SdkBaseModel):
    """Exactly one member is set."""

    static_override: Optional[StaticOverride] = Field(default=UNSET, alias="staticOverride")
    weighted_override: Optional[WeightedOverride] = Field(default=UNSET, alias="weightedOverride")


class ConfigurationBundleActionDict(TypedDict):
    static_override: NotRequired[StaticOverrideDict]
    weighted_override: NotRequired[WeightedOverrideDict]
