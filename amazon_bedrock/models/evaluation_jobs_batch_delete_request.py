from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationJobsBatchDeleteRequest(SdkBaseModel):
    job_identifiers: list[str] = Field(alias="jobIdentifiers")
    """A list of one or more evaluation job Amazon Resource Names (ARNs) you want to delete."""


class EvaluationJobsBatchDeleteRequestDict(TypedDict):
    job_identifiers: list[str]
