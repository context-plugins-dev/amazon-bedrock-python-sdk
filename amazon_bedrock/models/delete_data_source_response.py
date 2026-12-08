from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_variant_fdprcm import StatusVariantFdprcmOrStr


class DeleteDataSourceResponse(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base to which the data source that was deleted belonged."""

    data_source_id: str = Field(alias="dataSourceId")
    """The unique identifier of the data source that was deleted."""

    status: StatusVariantFdprcmOrStr
    """The status of the data source."""


class DeleteDataSourceResponseDict(TypedDict):
    knowledge_base_id: str
    data_source_id: str
    status: StatusVariantFdprcmOrStr
