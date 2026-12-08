from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .llm_extraction_config import LlmExtractionConfig, LlmExtractionConfigDict


class BedrockAgentcoreControlExtractionConfig(SdkBaseModel):
    """Exactly one member is set."""

    llm_extraction_config: Optional[LlmExtractionConfig] = Field(default=UNSET, alias="llmExtractionConfig")


class BedrockAgentcoreControlExtractionConfigDict(TypedDict):
    llm_extraction_config: NotRequired[LlmExtractionConfigDict]
