from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_tool_input_schema import BedrockAgentToolInputSchema, BedrockAgentToolInputSchemaDict


class BedrockAgentToolSpecification(SdkBaseModel):
    name: str
    """The name of the tool."""

    description: Optional[str] = UNSET
    """The description of the tool."""

    input_schema: BedrockAgentToolInputSchema = Field(alias="inputSchema")
    """Exactly one member is set."""

    strict: Optional[bool] = UNSET
    """Whether the tool schema is strictly enforced."""


class BedrockAgentToolSpecificationDict(TypedDict):
    name: str
    description: NotRequired[str]
    input_schema: BedrockAgentToolInputSchemaDict
    strict: NotRequired[bool]
