from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ModelPackageArnDataSource(SdkBaseModel):
    model_package_arn: str = Field(alias="modelPackageArn")
    """The Amazon Resource Name (ARN) of the SageMaker AI model package. The ARN must be for a model package of
    restricted type. To use a model package ARN, you must have the sagemaker:DescribeModelPackage and
    sagemaker:AccessModelPackageData permissions on the model package resource."""


class ModelPackageArnDataSourceDict(TypedDict):
    model_package_arn: str
