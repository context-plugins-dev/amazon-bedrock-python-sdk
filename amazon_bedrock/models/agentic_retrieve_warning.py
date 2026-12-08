from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_guardrail_warning import AgenticRetrieveGuardrailWarning, AgenticRetrieveGuardrailWarningDict
from .agentic_retrieve_warning_message import AgenticRetrieveWarningMessage, AgenticRetrieveWarningMessageDict


class AgenticRetrieveWarning(SdkBaseModel):
    """Exactly one member is set."""

    message: Optional[AgenticRetrieveWarningMessage] = UNSET
    guardrail: Optional[AgenticRetrieveGuardrailWarning] = UNSET


class AgenticRetrieveWarningDict(TypedDict):
    message: NotRequired[AgenticRetrieveWarningMessageDict]
    guardrail: NotRequired[AgenticRetrieveGuardrailWarningDict]
