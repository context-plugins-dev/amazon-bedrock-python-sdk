from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_source import DataSource, DataSourceDict


class CreateDataSourceResponse(SdkBaseModel):
    data_source: DataSource = Field(alias="dataSource")


class CreateDataSourceResponseDict(TypedDict):
    data_source: DataSourceDict
