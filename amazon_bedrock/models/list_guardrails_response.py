from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_summary import GuardrailSummary, GuardrailSummaryDict


class ListGuardrailsResponse(SdkBaseModel):
    guardrails: list[GuardrailSummary]
    """A list of objects, each of which contains details about a guardrail."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more results than were returned in the response, the response returns a nextToken that you can send
    in another ListGuardrails request to see the next batch of results."""


class ListGuardrailsResponseDict(TypedDict):
    guardrails: list[GuardrailSummaryDict]
    next_token: NotRequired[str]
