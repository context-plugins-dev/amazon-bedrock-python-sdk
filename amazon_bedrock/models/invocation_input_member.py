from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_invocation_input import ApiInvocationInput, ApiInvocationInputDict
from .function_invocation_input import FunctionInvocationInput, FunctionInvocationInputDict


class InvocationInputMember(SdkBaseModel):
    """Exactly one member is set."""

    api_invocation_input: Optional[ApiInvocationInput] = Field(default=UNSET, alias="apiInvocationInput")
    function_invocation_input: Optional[FunctionInvocationInput] = Field(default=UNSET, alias="functionInvocationInput")


class InvocationInputMemberDict(TypedDict):
    api_invocation_input: NotRequired[ApiInvocationInputDict]
    function_invocation_input: NotRequired[FunctionInvocationInputDict]
