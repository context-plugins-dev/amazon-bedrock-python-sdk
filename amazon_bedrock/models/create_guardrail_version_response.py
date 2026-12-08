from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateGuardrailVersionResponse(SdkBaseModel):
    guardrail_id: str = Field(alias="guardrailId")
    """The unique identifier of the guardrail."""

    version: str
    """The number of the version of the guardrail."""


class CreateGuardrailVersionResponseDict(TypedDict):
    guardrail_id: str
    version: str
