from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SupportTerm(SdkBaseModel):
    refund_policy_description: Optional[str] = Field(default=UNSET, alias="refundPolicyDescription")
    """Describes the refund policy."""


class SupportTermDict(TypedDict):
    refund_policy_description: NotRequired[str]
