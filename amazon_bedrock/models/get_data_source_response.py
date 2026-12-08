from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_source import DataSource, DataSourceDict


class GetDataSourceResponse(SdkBaseModel):
    data_source: DataSource = Field(alias="dataSource")


class GetDataSourceResponseDict(TypedDict):
    data_source: DataSourceDict
