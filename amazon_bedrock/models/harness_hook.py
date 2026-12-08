from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_after_invocation_hook import HarnessAfterInvocationHook, HarnessAfterInvocationHookDict
from .harness_after_tool_call_hook import HarnessAfterToolCallHook, HarnessAfterToolCallHookDict
from .harness_before_invocation_hook import HarnessBeforeInvocationHook, HarnessBeforeInvocationHookDict
from .harness_before_tool_call_hook import HarnessBeforeToolCallHook, HarnessBeforeToolCallHookDict


class HarnessHook(SdkBaseModel):
    """Exactly one member is set."""

    before_invocation: Optional[HarnessBeforeInvocationHook] = Field(default=UNSET, alias="beforeInvocation")
    after_invocation: Optional[HarnessAfterInvocationHook] = Field(default=UNSET, alias="afterInvocation")
    before_tool_call: Optional[HarnessBeforeToolCallHook] = Field(default=UNSET, alias="beforeToolCall")
    after_tool_call: Optional[HarnessAfterToolCallHook] = Field(default=UNSET, alias="afterToolCall")


class HarnessHookDict(TypedDict):
    before_invocation: NotRequired[HarnessBeforeInvocationHookDict]
    after_invocation: NotRequired[HarnessAfterInvocationHookDict]
    before_tool_call: NotRequired[HarnessBeforeToolCallHookDict]
    after_tool_call: NotRequired[HarnessAfterToolCallHookDict]
