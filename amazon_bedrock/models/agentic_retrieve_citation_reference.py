from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AgenticRetrieveCitationReference(SdkBaseModel):
    result_index: int = Field(alias="resultIndex")
    """Index into the results array on the same event."""


class AgenticRetrieveCitationReferenceDict(TypedDict):
    result_index: int
