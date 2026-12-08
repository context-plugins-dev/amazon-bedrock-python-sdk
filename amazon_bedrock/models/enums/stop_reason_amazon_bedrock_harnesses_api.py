from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StopReasonAmazonBedrockHarnessesApi(str, Enum):
    """The reason the agent stopped generating."""

    END_TURN = "end_turn"
    TOOL_USE = "tool_use"
    TOOL_RESULT = "tool_result"
    MAX_TOKENS = "max_tokens"
    STOP_SEQUENCE = "stop_sequence"
    CONTENT_FILTERED = "content_filtered"
    MALFORMED_MODEL_OUTPUT = "malformed_model_output"
    MALFORMED_TOOL_USE = "malformed_tool_use"
    INTERRUPTED = "interrupted"
    PARTIAL_TURN = "partial_turn"
    MODEL_CONTEXT_WINDOW_EXCEEDED = "model_context_window_exceeded"
    MAX_ITERATIONS_EXCEEDED = "max_iterations_exceeded"
    MAX_OUTPUT_TOKENS_EXCEEDED = "max_output_tokens_exceeded"
    TIMEOUT_EXCEEDED = "timeout_exceeded"
    HOOK_STOPPED = "hook_stopped"

    __str__ = str.__str__


StopReasonAmazonBedrockHarnessesApiOrStr: TypeAlias = Annotated[
    StopReasonAmazonBedrockHarnessesApi | str, open_enum_validator(StopReasonAmazonBedrockHarnessesApi)
]
