from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .neptune_analytics_field_mapping import NeptuneAnalyticsFieldMapping, NeptuneAnalyticsFieldMappingDict


class NeptuneAnalyticsConfiguration(SdkBaseModel):
    graph_arn: str = Field(alias="graphArn")
    """The Amazon Resource Name (ARN) of the Neptune Analytics vector store."""

    field_mapping: NeptuneAnalyticsFieldMapping = Field(alias="fieldMapping")


class NeptuneAnalyticsConfigurationDict(TypedDict):
    graph_arn: str
    field_mapping: NeptuneAnalyticsFieldMappingDict
