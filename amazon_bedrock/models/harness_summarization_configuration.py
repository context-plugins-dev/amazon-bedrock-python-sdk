from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessSummarizationConfiguration(SdkBaseModel):
    summary_ratio: Optional[float] = Field(default=UNSET, alias="summaryRatio")
    """The ratio of content to summarize."""

    preserve_recent_messages: Optional[int] = Field(default=UNSET, alias="preserveRecentMessages")
    """The number of recent messages to preserve without summarization."""

    summarization_system_prompt: Optional[str] = Field(default=UNSET, alias="summarizationSystemPrompt")
    """The system prompt used for generating summaries."""


class HarnessSummarizationConfigurationDict(TypedDict):
    summary_ratio: NotRequired[float]
    preserve_recent_messages: NotRequired[int]
    summarization_system_prompt: NotRequired[str]
