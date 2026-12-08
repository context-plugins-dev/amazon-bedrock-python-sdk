from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AgentCardDefinition(SdkBaseModel):
    schema_version: Optional[str] = Field(default=UNSET, alias="schemaVersion")
    """The schema version of the agent card definition."""

    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The inline content of the agent card definition."""


class AgentCardDefinitionDict(TypedDict):
    schema_version: NotRequired[str]
    inline_content: NotRequired[str]
