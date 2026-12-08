from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_extraction_configuration import CustomExtractionConfiguration, CustomExtractionConfigurationDict


class ExtractionConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    custom_extraction_configuration: Optional[CustomExtractionConfiguration] = Field(
        default=UNSET, alias="customExtractionConfiguration"
    )
    """Exactly one member is set."""


class ExtractionConfigurationDict(TypedDict):
    custom_extraction_configuration: NotRequired[CustomExtractionConfigurationDict]
