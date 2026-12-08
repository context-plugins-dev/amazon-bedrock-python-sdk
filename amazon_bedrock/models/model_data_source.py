from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_data_source import S3DataSource, S3DataSourceDict


class ModelDataSource(SdkBaseModel):
    """Exactly one member is set."""

    s3_data_source: Optional[S3DataSource] = Field(default=UNSET, alias="s3DataSource")


class ModelDataSourceDict(TypedDict):
    s3_data_source: NotRequired[S3DataSourceDict]
