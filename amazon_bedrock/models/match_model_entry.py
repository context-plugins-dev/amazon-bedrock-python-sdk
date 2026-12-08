from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operator_match_model_entry import OperatorMatchModelEntryOrStr


class MatchModelEntry(SdkBaseModel):
    value: str
    """The model ID or pattern to match. With the StringLike operator, you can use * and ? as wildcards, for example
    anthropic.claude-*."""

    operator: Optional[OperatorMatchModelEntryOrStr] = UNSET
    """The operator to use when comparing the requested model to the value: StringEquals – Requires an exact match.
    StringLike – Supports wildcard patterns using * and ?. This is the default."""


class MatchModelEntryDict(TypedDict):
    value: str
    operator: NotRequired[OperatorMatchModelEntryOrStr]
