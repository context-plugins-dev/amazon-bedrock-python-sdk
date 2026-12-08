from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operator import OperatorOrStr
from .memory_record_left_expression import MemoryRecordLeftExpression, MemoryRecordLeftExpressionDict
from .memory_record_right_expression import MemoryRecordRightExpression, MemoryRecordRightExpressionDict


class MemoryMetadataFilterExpression(SdkBaseModel):
    left: MemoryRecordLeftExpression
    """Exactly one member is set."""

    operator: OperatorOrStr
    """The relationship between the metadata key and value to match when applying the metadata filter."""

    right: Optional[MemoryRecordRightExpression] = UNSET
    """Exactly one member is set."""


class MemoryMetadataFilterExpressionDict(TypedDict):
    left: MemoryRecordLeftExpressionDict
    operator: OperatorOrStr
    right: NotRequired[MemoryRecordRightExpressionDict]
