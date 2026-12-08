from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_image_coverage import GuardrailImageCoverage, GuardrailImageCoverageDict
from .guardrail_text_characters_coverage import GuardrailTextCharactersCoverage, GuardrailTextCharactersCoverageDict


class GuardrailCoverage(SdkBaseModel):
    text_characters: Optional[GuardrailTextCharactersCoverage] = Field(default=UNSET, alias="textCharacters")
    images: Optional[GuardrailImageCoverage] = UNSET


class GuardrailCoverageDict(TypedDict):
    text_characters: NotRequired[GuardrailTextCharactersCoverageDict]
    images: NotRequired[GuardrailImageCoverageDict]
