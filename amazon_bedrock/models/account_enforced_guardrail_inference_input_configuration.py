from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_enforcement import ModelEnforcement, ModelEnforcementDict
from .selective_content_guarding import SelectiveContentGuarding, SelectiveContentGuardingDict


class AccountEnforcedGuardrailInferenceInputConfiguration(SdkBaseModel):
    guardrail_identifier: str = Field(alias="guardrailIdentifier")
    """Identifier for the guardrail, could be the ID or the ARN."""

    guardrail_version: str = Field(alias="guardrailVersion")
    """Numerical guardrail version."""

    selective_content_guarding: Optional[SelectiveContentGuarding] = Field(
        default=UNSET, alias="selectiveContentGuarding"
    )
    model_enforcement: Optional[ModelEnforcement] = Field(default=UNSET, alias="modelEnforcement")


class AccountEnforcedGuardrailInferenceInputConfigurationDict(TypedDict):
    guardrail_identifier: str
    guardrail_version: str
    selective_content_guarding: NotRequired[SelectiveContentGuardingDict]
    model_enforcement: NotRequired[ModelEnforcementDict]
