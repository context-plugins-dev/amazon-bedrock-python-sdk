from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .query_generation_input import QueryGenerationInput, QueryGenerationInputDict
from .transformation_configuration import TransformationConfiguration, TransformationConfigurationDict


class GenerateQueryRequest(SdkBaseModel):
    query_generation_input: QueryGenerationInput = Field(alias="queryGenerationInput")
    transformation_configuration: TransformationConfiguration = Field(alias="transformationConfiguration")


class GenerateQueryRequestDict(TypedDict):
    query_generation_input: QueryGenerationInputDict
    transformation_configuration: TransformationConfigurationDict
