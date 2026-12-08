from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_bundle_reference import ConfigurationBundleReference, ConfigurationBundleReferenceDict


class TrafficSplitEntry(SdkBaseModel):
    name: str
    """The name of this traffic split variant."""

    weight: int
    """The percentage of traffic to route to this variant. Weights across all entries must sum to 100."""

    configuration_bundle: ConfigurationBundleReference = Field(alias="configurationBundle")
    description: Optional[str] = UNSET
    """The description of this traffic split variant."""

    metadata: Optional[dict[str, str]] = UNSET
    """Key-value metadata associated with this traffic split variant."""


class TrafficSplitEntryDict(TypedDict):
    name: str
    weight: int
    configuration_bundle: ConfigurationBundleReferenceDict
    description: NotRequired[str]
    metadata: NotRequired[dict[str, str]]
