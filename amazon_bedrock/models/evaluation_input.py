from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationInput(SdkBaseModel):
    """Exactly one member is set."""

    session_spans: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="sessionSpans")
    """The collection of spans representing agent execution traces within a session. Each span contains detailed
    information about tool calls, model interactions, and other agent activities that can be evaluated for quality and
    performance."""


class EvaluationInputDict(TypedDict):
    session_spans: NotRequired[list[dict[str, Any]]]
