from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .server_definition import ServerDefinition, ServerDefinitionDict
from .tools_definition import ToolsDefinition, ToolsDefinitionDict


class McpDescriptor(SdkBaseModel):
    server: ServerDefinition
    tools: ToolsDefinition


class McpDescriptorDict(TypedDict):
    server: ServerDefinitionDict
    tools: ToolsDefinitionDict
