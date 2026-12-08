from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.input_tags import InputTagsOrStr
from .model_enforcement import ModelEnforcement, ModelEnforcementDict
from .selective_content_guarding import SelectiveContentGuarding, SelectiveContentGuardingDict


class AccountEnforcedGuardrailOutputConfiguration(SdkBaseModel):
    config_id: Optional[str] = Field(default=UNSET, alias="configId")
    """Unique ID for the account enforced configuration."""

    guardrail_arn: Optional[str] = Field(default=UNSET, alias="guardrailArn")
    """ARN representation for the guardrail."""

    guardrail_id: Optional[str] = Field(default=UNSET, alias="guardrailId")
    """Unique ID for the guardrail."""

    input_tags: Optional[InputTagsOrStr] = Field(default=UNSET, alias="inputTags")
    """Whether to honor or ignore input tags at runtime."""

    selective_content_guarding: Optional[SelectiveContentGuarding] = Field(
        default=UNSET, alias="selectiveContentGuarding"
    )
    guardrail_version: Optional[str] = Field(default=UNSET, alias="guardrailVersion")
    """Numerical guardrail version."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Timestamp."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The ARN of the role used to update the configuration."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """Timestamp."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The ARN of the role used to update the configuration."""

    owner: Optional[str] = UNSET
    """Configuration owner type."""

    model_enforcement: Optional[ModelEnforcement] = Field(default=UNSET, alias="modelEnforcement")


class AccountEnforcedGuardrailOutputConfigurationDict(TypedDict):
    config_id: NotRequired[str]
    guardrail_arn: NotRequired[str]
    guardrail_id: NotRequired[str]
    input_tags: NotRequired[InputTagsOrStr]
    selective_content_guarding: NotRequired[SelectiveContentGuardingDict]
    guardrail_version: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    owner: NotRequired[str]
    model_enforcement: NotRequired[ModelEnforcementDict]
