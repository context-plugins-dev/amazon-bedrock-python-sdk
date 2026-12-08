from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PromptSummary(SdkBaseModel):
    name: str
    """The name of the prompt."""

    description: Optional[str] = UNSET
    """The description of the prompt."""

    id: str
    """The unique identifier of the prompt."""

    arn: str
    """The Amazon Resource Name (ARN) of the prompt or the prompt version (if you specified a version in the
    request)."""

    version: str
    """The version of the prompt that this summary applies to."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the prompt was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the prompt was last updated."""


class PromptSummaryDict(TypedDict):
    name: str
    description: NotRequired[str]
    id: str
    arn: str
    version: str
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
