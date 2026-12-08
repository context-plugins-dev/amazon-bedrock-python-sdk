from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RedshiftQueryEngineAwsDataCatalogStorageConfiguration(SdkBaseModel):
    table_names: list[str] = Field(alias="tableNames")
    """A list of names of the tables to use."""


class RedshiftQueryEngineAwsDataCatalogStorageConfigurationDict(TypedDict):
    table_names: list[str]
