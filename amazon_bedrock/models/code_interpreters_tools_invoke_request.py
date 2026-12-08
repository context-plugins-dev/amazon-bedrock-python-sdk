from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr
from .tool_arguments import ToolArguments, ToolArgumentsDict


class CodeInterpretersToolsInvokeRequest(SdkBaseModel):
    name: NameOrStr
    """The name of the code interpreter to invoke."""

    arguments: Optional[ToolArguments] = UNSET


class CodeInterpretersToolsInvokeRequestDict(TypedDict):
    name: NameOrStr
    arguments: NotRequired[ToolArgumentsDict]
