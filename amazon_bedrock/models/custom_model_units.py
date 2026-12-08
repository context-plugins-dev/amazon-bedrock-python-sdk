from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomModelUnits(SdkBaseModel):
    custom_model_units_per_model_copy: Optional[int] = Field(default=UNSET, alias="customModelUnitsPerModelCopy")
    """The number of custom model units used to host a model copy."""

    custom_model_units_version: Optional[str] = Field(default=UNSET, alias="customModelUnitsVersion")
    """The version of the custom model unit. Use to determine the billing rate for the custom model unit."""


class CustomModelUnitsDict(TypedDict):
    custom_model_units_per_model_copy: NotRequired[int]
    custom_model_units_version: NotRequired[str]
