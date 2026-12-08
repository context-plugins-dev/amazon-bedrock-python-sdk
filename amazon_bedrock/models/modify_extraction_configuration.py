from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_extraction_configuration_input import (
    CustomExtractionConfigurationInput,
    CustomExtractionConfigurationInputDict,
)


class ModifyExtractionConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    custom_extraction_configuration: Optional[CustomExtractionConfigurationInput] = Field(
        default=UNSET, alias="customExtractionConfiguration"
    )
    """Exactly one member is set."""


class ModifyExtractionConfigurationDict(TypedDict):
    custom_extraction_configuration: NotRequired[CustomExtractionConfigurationInputDict]
