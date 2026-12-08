from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .agentic_retrieve_stream_response_output import (
    AgenticRetrieveStreamResponseOutput,
    AgenticRetrieveStreamResponseOutputDict,
)


class AgenticRetrieveStreamResponse(SdkBaseModel):
    stream: AgenticRetrieveStreamResponseOutput
    """Exactly one member is set."""


class AgenticRetrieveStreamResponseDict(TypedDict):
    stream: AgenticRetrieveStreamResponseOutputDict
