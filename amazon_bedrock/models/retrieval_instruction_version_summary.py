from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class RetrievalInstructionVersionSummary(SdkBaseModel):
    version: str
    """The version number."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """When this version was created."""


class RetrievalInstructionVersionSummaryDict(TypedDict):
    version: str
    created_at: RFC3339DateTime
