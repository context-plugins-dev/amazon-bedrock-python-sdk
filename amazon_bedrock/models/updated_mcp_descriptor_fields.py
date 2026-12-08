from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_server_definition import UpdatedServerDefinition, UpdatedServerDefinitionDict
from .updated_tools_definition import UpdatedToolsDefinition, UpdatedToolsDefinitionDict


class UpdatedMcpDescriptorFields(SdkBaseModel):
    server: Optional[UpdatedServerDefinition] = UNSET
    tools: Optional[UpdatedToolsDefinition] = UNSET


class UpdatedMcpDescriptorFieldsDict(TypedDict):
    server: NotRequired[UpdatedServerDefinitionDict]
    tools: NotRequired[UpdatedToolsDefinitionDict]
