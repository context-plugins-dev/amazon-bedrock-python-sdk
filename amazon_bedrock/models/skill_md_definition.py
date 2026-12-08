from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SkillMdDefinition(SdkBaseModel):
    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The inline markdown content of the skill definition."""


class SkillMdDefinitionDict(TypedDict):
    inline_content: NotRequired[str]
