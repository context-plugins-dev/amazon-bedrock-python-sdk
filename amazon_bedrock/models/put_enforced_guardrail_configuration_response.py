from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PutEnforcedGuardrailConfigurationResponse(SdkBaseModel):
    config_id: Optional[str] = Field(default=UNSET, alias="configId")
    """Unique ID for the account enforced configuration."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """Timestamp."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The ARN of the role used to update the configuration."""


class PutEnforcedGuardrailConfigurationResponseDict(TypedDict):
    config_id: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
