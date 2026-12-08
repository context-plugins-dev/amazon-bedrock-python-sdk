from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.parsing_modality import ParsingModalityOrStr


class BedrockDataAutomationConfiguration(SdkBaseModel):
    parsing_modality: Optional[ParsingModalityOrStr] = Field(default=UNSET, alias="parsingModality")
    """Specifies whether to enable parsing of multimodal data, including both text and/or images."""


class BedrockDataAutomationConfigurationDict(TypedDict):
    parsing_modality: NotRequired[ParsingModalityOrStr]
