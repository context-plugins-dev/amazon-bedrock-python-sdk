from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data_source import DataSource, DataSourceDict


class UpdateDataSourceResponse(SdkBaseModel):
    data_source: DataSource = Field(alias="dataSource")


class UpdateDataSourceResponseDict(TypedDict):
    data_source: DataSourceDict
