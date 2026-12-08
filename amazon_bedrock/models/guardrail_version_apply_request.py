from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.output_scope import OutputScopeOrStr
from .enums.source_guardrail_version_apply_request import SourceGuardrailVersionApplyRequestOrStr
from .guardrail_content_block import GuardrailContentBlock, GuardrailContentBlockDict


class GuardrailVersionApplyRequest(SdkBaseModel):
    source: SourceGuardrailVersionApplyRequestOrStr
    """The source of data used in the request to apply the guardrail."""

    content: list[GuardrailContentBlock]
    """The content details used in the request to apply the guardrail."""

    output_scope: Optional[OutputScopeOrStr] = Field(default=UNSET, alias="outputScope")
    """Specifies the scope of the output that you get in the response. Set to FULL to return the entire output,
    including any detected and non-detected entries in the response for enhanced debugging. Note that the full output
    scope doesn't apply to word filters or regex in sensitive information filters. It does apply to all other filtering
    policies, including sensitive information with filters that can detect personally identifiable information (PII)."""


class GuardrailVersionApplyRequestDict(TypedDict):
    source: SourceGuardrailVersionApplyRequestOrStr
    content: list[GuardrailContentBlockDict]
    output_scope: NotRequired[OutputScopeOrStr]
