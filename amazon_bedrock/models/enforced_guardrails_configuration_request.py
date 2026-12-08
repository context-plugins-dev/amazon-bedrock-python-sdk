from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_enforced_guardrail_inference_input_configuration import (
    AccountEnforcedGuardrailInferenceInputConfiguration,
    AccountEnforcedGuardrailInferenceInputConfigurationDict,
)


class EnforcedGuardrailsConfigurationRequest(SdkBaseModel):
    config_id: Optional[str] = Field(default=UNSET, alias="configId")
    """Unique ID for the account enforced configuration."""

    guardrail_inference_config: AccountEnforcedGuardrailInferenceInputConfiguration = Field(
        alias="guardrailInferenceConfig"
    )


class EnforcedGuardrailsConfigurationRequestDict(TypedDict):
    config_id: NotRequired[str]
    guardrail_inference_config: AccountEnforcedGuardrailInferenceInputConfigurationDict
