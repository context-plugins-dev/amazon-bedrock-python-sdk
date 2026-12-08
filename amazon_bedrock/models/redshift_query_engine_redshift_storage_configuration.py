from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RedshiftQueryEngineRedshiftStorageConfiguration(SdkBaseModel):
    database_name: str = Field(alias="databaseName")
    """The name of the Amazon Redshift database."""


class RedshiftQueryEngineRedshiftStorageConfigurationDict(TypedDict):
    database_name: str
