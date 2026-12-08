from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PreProcessingParsedResponse(SdkBaseModel):
    rationale: Optional[str] = UNSET
    """The text returned by the parsing of the pre-processing step, explaining the steps that the agent plans to take in
    orchestration, if the user input is valid."""

    is_valid: Optional[bool] = Field(default=UNSET, alias="isValid")
    """Whether the user input is valid or not. If false, the agent doesn't proceed to orchestration."""


class PreProcessingParsedResponseDict(TypedDict):
    rationale: NotRequired[str]
    is_valid: NotRequired[bool]
