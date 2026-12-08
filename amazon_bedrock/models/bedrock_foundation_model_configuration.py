from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.parsing_modality import ParsingModalityOrStr
from .parsing_prompt import ParsingPrompt, ParsingPromptDict


class BedrockFoundationModelConfiguration(SdkBaseModel):
    model_arn: str = Field(alias="modelArn")
    """The ARN of the foundation model to use for parsing."""

    parsing_prompt: Optional[ParsingPrompt] = Field(default=UNSET, alias="parsingPrompt")
    parsing_modality: Optional[ParsingModalityOrStr] = Field(default=UNSET, alias="parsingModality")
    """Specifies whether to enable parsing of multimodal data, including both text and/or images."""


class BedrockFoundationModelConfigurationDict(TypedDict):
    model_arn: str
    parsing_prompt: NotRequired[ParsingPromptDict]
    parsing_modality: NotRequired[ParsingModalityOrStr]
