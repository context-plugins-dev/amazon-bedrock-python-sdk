from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operator_amazon_bedrock_sessions_api import OperatorAmazonBedrockSessionsApiOrStr
from .left_expression import LeftExpression, LeftExpressionDict
from .right_expression import RightExpression, RightExpressionDict


class EventMetadataFilterExpression(SdkBaseModel):
    left: LeftExpression
    """Exactly one member is set."""

    operator: OperatorAmazonBedrockSessionsApiOrStr
    """Operator applied to the event metadata filter expression."""

    right: Optional[RightExpression] = UNSET
    """Exactly one member is set."""


class EventMetadataFilterExpressionDict(TypedDict):
    left: LeftExpressionDict
    operator: OperatorAmazonBedrockSessionsApiOrStr
    right: NotRequired[RightExpressionDict]
