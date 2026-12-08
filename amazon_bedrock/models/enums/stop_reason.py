from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StopReason(str, Enum):
    """The reason why the model stopped generating output."""

    END_TURN = "end_turn"
    TOOL_USE = "tool_use"
    MAX_TOKENS = "max_tokens"
    STOP_SEQUENCE = "stop_sequence"
    GUARDRAIL_INTERVENED = "guardrail_intervened"
    CONTENT_FILTERED = "content_filtered"
    MALFORMED_MODEL_OUTPUT = "malformed_model_output"
    MALFORMED_TOOL_USE = "malformed_tool_use"
    MODEL_CONTEXT_WINDOW_EXCEEDED = "model_context_window_exceeded"

    __str__ = str.__str__


StopReasonOrStr: TypeAlias = Annotated[StopReason | str, open_enum_validator(StopReason)]
