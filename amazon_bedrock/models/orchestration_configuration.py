from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .query_transformation_configuration import QueryTransformationConfiguration, QueryTransformationConfigurationDict


class OrchestrationConfiguration(SdkBaseModel):
    query_transformation_configuration: QueryTransformationConfiguration = Field(
        alias="queryTransformationConfiguration"
    )


class OrchestrationConfigurationDict(TypedDict):
    query_transformation_configuration: QueryTransformationConfigurationDict
