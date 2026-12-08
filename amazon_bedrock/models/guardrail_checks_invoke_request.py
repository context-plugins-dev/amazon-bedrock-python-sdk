from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_checks_config import GuardrailChecksConfig, GuardrailChecksConfigDict
from .guardrail_checks_message import GuardrailChecksMessage, GuardrailChecksMessageDict


class GuardrailChecksInvokeRequest(SdkBaseModel):
    messages: list[GuardrailChecksMessage]
    """The messages to evaluate against the specified guardrail checks. Each message includes a role and one or more
    content blocks."""

    checks: GuardrailChecksConfig


class GuardrailChecksInvokeRequestDict(TypedDict):
    messages: list[GuardrailChecksMessageDict]
    checks: GuardrailChecksConfigDict
