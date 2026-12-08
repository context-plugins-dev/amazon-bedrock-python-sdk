from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnreachableNodeFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the unreachable node."""


class UnreachableNodeFlowValidationDetailsDict(TypedDict):
    node: str
