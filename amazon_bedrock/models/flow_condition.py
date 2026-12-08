from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowCondition(SdkBaseModel):
    name: str
    """A name for the condition that you can reference."""

    expression: Optional[str] = UNSET
    """Defines the condition. You must refer to at least one of the inputs in the condition. For more information,
    expand the Condition node section in Node types in prompt flows."""


class FlowConditionDict(TypedDict):
    name: str
    expression: NotRequired[str]
