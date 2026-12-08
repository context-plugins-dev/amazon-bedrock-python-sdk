from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.role_guardrail_checks_message import RoleGuardrailChecksMessageOrStr
from .guardrail_checks_content_block import GuardrailChecksContentBlock, GuardrailChecksContentBlockDict


class GuardrailChecksMessage(SdkBaseModel):
    role: RoleGuardrailChecksMessageOrStr
    """The role of the message sender."""

    content: list[GuardrailChecksContentBlock]
    """The content blocks for the message."""


class GuardrailChecksMessageDict(TypedDict):
    role: RoleGuardrailChecksMessageOrStr
    content: list[GuardrailChecksContentBlockDict]
