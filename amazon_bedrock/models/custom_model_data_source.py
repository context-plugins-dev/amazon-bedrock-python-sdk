from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .model_package_arn_data_source import ModelPackageArnDataSource, ModelPackageArnDataSourceDict


class CustomModelDataSource(SdkBaseModel):
    """Exactly one member is set."""

    model_package_arn_data_source: Optional[ModelPackageArnDataSource] = Field(
        default=UNSET, alias="modelPackageArnDataSource"
    )


class CustomModelDataSourceDict(TypedDict):
    model_package_arn_data_source: NotRequired[ModelPackageArnDataSourceDict]
