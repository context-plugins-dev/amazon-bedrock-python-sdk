from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_agent_resource import PromptAgentResource, PromptAgentResourceDict


class PromptGenAiResource(SdkBaseModel):
    """Exactly one member is set."""

    agent: Optional[PromptAgentResource] = UNSET


class PromptGenAiResourceDict(TypedDict):
    agent: NotRequired[PromptAgentResourceDict]
