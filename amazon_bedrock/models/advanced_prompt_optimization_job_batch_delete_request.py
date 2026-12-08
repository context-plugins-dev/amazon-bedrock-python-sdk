from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdvancedPromptOptimizationJobBatchDeleteRequest(SdkBaseModel):
    job_identifiers: list[str] = Field(alias="jobIdentifiers")
    """A list of advanced prompt optimization job identifiers (ARNs or IDs) to delete."""


class AdvancedPromptOptimizationJobBatchDeleteRequestDict(TypedDict):
    job_identifiers: list[str]
