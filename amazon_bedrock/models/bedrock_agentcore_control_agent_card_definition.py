from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlAgentCardDefinition(SdkBaseModel):
    schema_version: Optional[str] = Field(default=UNSET, alias="schemaVersion")
    """The schema version of the agent card based on the A2A protocol specification."""

    inline_content: Optional[str] = Field(default=UNSET, alias="inlineContent")
    """The JSON content containing the A2A agent card definition, conforming to the A2A protocol specification."""


class BedrockAgentcoreControlAgentCardDefinitionDict(TypedDict):
    schema_version: NotRequired[str]
    inline_content: NotRequired[str]
