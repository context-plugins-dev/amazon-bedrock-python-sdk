from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchDeleteEvaluationJobError(SdkBaseModel):
    job_identifier: str = Field(alias="jobIdentifier")
    """The ARN of the evaluation job being deleted."""

    code: str
    """A HTTP status code of the evaluation job being deleted."""

    message: Optional[str] = UNSET
    """A status message about the evaluation job deletion."""


class BatchDeleteEvaluationJobErrorDict(TypedDict):
    job_identifier: str
    code: str
    message: NotRequired[str]
