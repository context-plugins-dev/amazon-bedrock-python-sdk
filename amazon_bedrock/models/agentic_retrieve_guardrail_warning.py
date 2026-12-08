from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_amazon_bedrock_operations_api import ActionAmazonBedrockOperationsApiOrStr


class AgenticRetrieveGuardrailWarning(SdkBaseModel):
    id: str
    """The unique identifier of the guardrail."""

    version: str
    """The version of the guardrail."""

    action: ActionAmazonBedrockOperationsApiOrStr
    """The action taken by the guardrail."""

    message: Optional[str] = UNSET
    """A message describing the guardrail evaluation result."""


class AgenticRetrieveGuardrailWarningDict(TypedDict):
    id: str
    version: str
    action: ActionAmazonBedrockOperationsApiOrStr
    message: NotRequired[str]
