from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SkillDefinition(SdkBaseModel):
    schema_version: Optional[str] = Field(default=UNSET, alias="schemaVersion")
    """The schema version of the skill definition. If you don't specify a version, the service detects it
    automatically."""

    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The inline content of the skill definition."""


class SkillDefinitionDict(TypedDict):
    schema_version: NotRequired[str]
    inline_content: NotRequired[str]
