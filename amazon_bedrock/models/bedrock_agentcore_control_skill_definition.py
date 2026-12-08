from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlSkillDefinition(SdkBaseModel):
    schema_version: Optional[str] = Field(default=UNSET, alias="schemaVersion")
    """The version of the skill definition schema."""

    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The JSON content containing the structured skill definition."""


class BedrockAgentcoreControlSkillDefinitionDict(TypedDict):
    schema_version: NotRequired[str]
    inline_content: NotRequired[str]
