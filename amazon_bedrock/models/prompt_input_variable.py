from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PromptInputVariable(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the variable."""


class PromptInputVariableDict(TypedDict):
    name: NotRequired[str]
