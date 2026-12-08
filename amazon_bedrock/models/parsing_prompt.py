from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ParsingPrompt(SdkBaseModel):
    parsing_prompt_text: str = Field(alias="parsingPromptText")
    """Instructions for interpreting the contents of a document."""


class ParsingPromptDict(TypedDict):
    parsing_prompt_text: str
