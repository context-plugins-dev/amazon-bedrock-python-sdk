from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.generative_output_language import GenerativeOutputLanguageOrStr
from .enums.input_language import InputLanguageOrStr


class AudioLanguageConfiguration(SdkBaseModel):
    input_languages: Optional[list[InputLanguageOrStr]] = Field(default=UNSET, alias="inputLanguages")
    generative_output_language: Optional[GenerativeOutputLanguageOrStr] = Field(
        default=UNSET, alias="generativeOutputLanguage"
    )
    identify_multiple_languages: Optional[bool] = Field(default=UNSET, alias="identifyMultipleLanguages")
    """Enable multiple language identification in audio"""


class AudioLanguageConfigurationDict(TypedDict):
    input_languages: NotRequired[list[InputLanguageOrStr]]
    generative_output_language: NotRequired[GenerativeOutputLanguageOrStr]
    identify_multiple_languages: NotRequired[bool]
