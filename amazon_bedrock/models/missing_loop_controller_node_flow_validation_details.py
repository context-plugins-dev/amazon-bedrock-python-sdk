from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MissingLoopControllerNodeFlowValidationDetails(SdkBaseModel):
    loop_node: str = Field(alias="loopNode")
    """The DoWhile loop in a flow that's missing a required LoopController node."""


class MissingLoopControllerNodeFlowValidationDetailsDict(TypedDict):
    loop_node: str
