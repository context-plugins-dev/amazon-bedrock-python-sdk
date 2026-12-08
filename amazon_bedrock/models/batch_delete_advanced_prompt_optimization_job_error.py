from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchDeleteAdvancedPromptOptimizationJobError(SdkBaseModel):
    job_identifier: str = Field(alias="jobIdentifier")
    """The identifier of the job that could not be deleted."""

    code: str
    """The error code for the deletion failure."""

    message: Optional[str] = UNSET
    """A message describing the error."""


class BatchDeleteAdvancedPromptOptimizationJobErrorDict(TypedDict):
    job_identifier: str
    code: str
    message: NotRequired[str]
