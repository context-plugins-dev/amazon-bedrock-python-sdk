from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_enforced_guardrail_output_configuration import (
    AccountEnforcedGuardrailOutputConfiguration,
    AccountEnforcedGuardrailOutputConfigurationDict,
)


class ListEnforcedGuardrailsConfigurationResponse(SdkBaseModel):
    guardrails_config: list[AccountEnforcedGuardrailOutputConfiguration] = Field(alias="guardrailsConfig")
    """Array of AccountEnforcedGuardrailOutputConfiguration objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Opaque continuation token of previous paginated response."""


class ListEnforcedGuardrailsConfigurationResponseDict(TypedDict):
    guardrails_config: list[AccountEnforcedGuardrailOutputConfigurationDict]
    next_token: NotRequired[str]
