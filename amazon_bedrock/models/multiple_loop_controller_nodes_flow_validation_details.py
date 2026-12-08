from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MultipleLoopControllerNodesFlowValidationDetails(SdkBaseModel):
    loop_node: str = Field(alias="loopNode")
    """The DoWhile loop in a flow that contains multiple LoopController nodes."""


class MultipleLoopControllerNodesFlowValidationDetailsDict(TypedDict):
    loop_node: str
