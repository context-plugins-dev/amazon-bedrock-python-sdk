from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invocation_result_member import InvocationResultMember, InvocationResultMemberDict


class ReturnControlResults(SdkBaseModel):
    invocation_id: Optional[str] = Field(default=UNSET, alias="invocationId")
    """The action's invocation ID."""

    return_control_invocation_results: Optional[list[InvocationResultMember]] = Field(
        default=UNSET, alias="returnControlInvocationResults"
    )
    """The action invocation result."""


class ReturnControlResultsDict(TypedDict):
    invocation_id: NotRequired[str]
    return_control_invocation_results: NotRequired[list[InvocationResultMemberDict]]
