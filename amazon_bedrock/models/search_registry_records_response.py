from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .registry_record_summary import RegistryRecordSummary, RegistryRecordSummaryDict


class SearchRegistryRecordsResponse(SdkBaseModel):
    registry_records: list[RegistryRecordSummary] = Field(alias="registryRecords")
    """The list of registry records that match the search query, ordered by relevance."""


class SearchRegistryRecordsResponseDict(TypedDict):
    registry_records: list[RegistryRecordSummaryDict]
