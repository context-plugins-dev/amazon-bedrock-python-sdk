from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operator_amazon_bedrock_rules_api import OperatorAmazonBedrockRulesApiOrStr


class IamPrincipal(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the IAM principal. Supports user, role, and assumed-role ARNs. Wildcards can be
    used with the StringLike operator."""

    operator: Optional[OperatorAmazonBedrockRulesApiOrStr] = UNSET
    """The match operator. StringEquals requires an exact match. StringLike supports wildcard patterns using * and ?."""


class IamPrincipalDict(TypedDict):
    arn: str
    operator: NotRequired[OperatorAmazonBedrockRulesApiOrStr]
