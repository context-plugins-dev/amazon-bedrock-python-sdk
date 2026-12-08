from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyStatementLocation(SdkBaseModel):
    lines: list[int]
    """The line numbers in the source document where this statement appears."""


class AutomatedReasoningPolicyStatementLocationDict(TypedDict):
    lines: list[int]
