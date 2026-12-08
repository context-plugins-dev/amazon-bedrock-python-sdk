from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.guardrail_origin import GuardrailOriginOrStr
from .enums.guardrail_ownership import GuardrailOwnershipOrStr


class AppliedGuardrailDetails(SdkBaseModel):
    guardrail_id: Optional[str] = Field(default=UNSET, alias="guardrailId")
    """The unique ID of the guardrail that was applied."""

    guardrail_version: Optional[str] = Field(default=UNSET, alias="guardrailVersion")
    """The version of the guardrail that was applied."""

    guardrail_arn: Optional[str] = Field(default=UNSET, alias="guardrailArn")
    """The ARN of the guardrail that was applied."""

    guardrail_origin: Optional[list[GuardrailOriginOrStr]] = Field(default=UNSET, alias="guardrailOrigin")
    """The origin of how the guardrail was applied. This can be either requested at the API level or enforced at the
    account or organization level as a default guardrail."""

    guardrail_ownership: Optional[GuardrailOwnershipOrStr] = Field(default=UNSET, alias="guardrailOwnership")
    """The ownership type of the guardrail, indicating whether it is owned by the requesting account or is a
    cross-account guardrail shared from another AWS account."""


class AppliedGuardrailDetailsDict(TypedDict):
    guardrail_id: NotRequired[str]
    guardrail_version: NotRequired[str]
    guardrail_arn: NotRequired[str]
    guardrail_origin: NotRequired[list[GuardrailOriginOrStr]]
    guardrail_ownership: NotRequired[GuardrailOwnershipOrStr]
