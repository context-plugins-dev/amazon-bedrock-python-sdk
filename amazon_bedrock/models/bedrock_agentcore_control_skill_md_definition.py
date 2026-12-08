from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlSkillMdDefinition(SdkBaseModel):
    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The markdown content describing the agent's skills in a human-readable format."""


class BedrockAgentcoreControlSkillMdDefinitionDict(TypedDict):
    inline_content: NotRequired[str]
