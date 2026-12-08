from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MissingLoopInputNodeFlowValidationDetails(SdkBaseModel):
    loop_node: str = Field(alias="loopNode")
    """The DoWhile loop in a flow that's missing a required LoopInput node."""


class MissingLoopInputNodeFlowValidationDetailsDict(TypedDict):
    loop_node: str
