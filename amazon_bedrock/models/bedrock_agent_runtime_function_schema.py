from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .function_definition import FunctionDefinition, FunctionDefinitionDict


class BedrockAgentRuntimeFunctionSchema(SdkBaseModel):
    """Exactly one member is set."""

    functions: Optional[list[FunctionDefinition]] = UNSET
    """A list of functions that each define an action in the action group."""


class BedrockAgentRuntimeFunctionSchemaDict(TypedDict):
    functions: NotRequired[list[FunctionDefinitionDict]]
