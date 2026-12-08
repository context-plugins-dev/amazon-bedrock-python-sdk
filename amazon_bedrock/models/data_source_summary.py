from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_fdprcm import StatusVariantFdprcmOrStr


class DataSourceSummary(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base to which the data source belongs."""

    data_source_id: str = Field(alias="dataSourceId")
    """The unique identifier of the data source."""

    name: str
    """The name of the data source."""

    status: StatusVariantFdprcmOrStr
    """The status of the data source."""

    description: Optional[str] = UNSET
    """The description of the data source."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time at which the data source was last updated."""


class DataSourceSummaryDict(TypedDict):
    knowledge_base_id: str
    data_source_id: str
    name: str
    status: StatusVariantFdprcmOrStr
    description: NotRequired[str]
    updated_at: RFC3339DateTime
