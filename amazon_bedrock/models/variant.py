from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .variant_configuration import VariantConfiguration, VariantConfigurationDict


class Variant(SdkBaseModel):
    name: str
    """The name of the variant. Must be C for control or T1 for treatment."""

    weight: int
    """The percentage of traffic to route to this variant. Weights across all variants must sum to 100."""

    variant_configuration: VariantConfiguration = Field(alias="variantConfiguration")


class VariantDict(TypedDict):
    name: str
    weight: int
    variant_configuration: VariantConfigurationDict
