from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationTarget(SdkBaseModel):
    """Exactly one member is set."""

    span_ids: Optional[list[str]] = Field(default=UNSET, alias="spanIds")
    """The list of specific span IDs to evaluate within the provided traces. Used to target evaluation at individual
    tool calls or specific operations within the agent's execution flow."""

    trace_ids: Optional[list[str]] = Field(default=UNSET, alias="traceIds")
    """The list of trace IDs to evaluate, representing complete request-response interactions. Used to evaluate entire
    conversation turns or specific agent interactions within a session."""


class EvaluationTargetDict(TypedDict):
    span_ids: NotRequired[list[str]]
    trace_ids: NotRequired[list[str]]
