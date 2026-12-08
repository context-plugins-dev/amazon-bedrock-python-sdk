from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .agentic_retrieve_generated_response import AgenticRetrieveGeneratedResponse, AgenticRetrieveGeneratedResponseDict
from .agentic_retrieve_result_item import AgenticRetrieveResultItem, AgenticRetrieveResultItemDict


class AgenticRetrieveResultEvent(SdkBaseModel):
    results: list[AgenticRetrieveResultItem]
    """The list of retrieved result items."""

    generated_response: Optional[AgenticRetrieveGeneratedResponse] = Field(default=UNSET, alias="generatedResponse")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Opaque continuation token for paginated results."""


class AgenticRetrieveResultEventDict(TypedDict):
    results: list[AgenticRetrieveResultItemDict]
    generated_response: NotRequired[AgenticRetrieveGeneratedResponseDict]
    next_token: NotRequired[str]
