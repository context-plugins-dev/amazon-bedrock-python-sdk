from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .transformation_lambda_configuration import (
    TransformationLambdaConfiguration,
    TransformationLambdaConfigurationDict,
)


class TransformationFunction(SdkBaseModel):
    transformation_lambda_configuration: TransformationLambdaConfiguration = Field(
        alias="transformationLambdaConfiguration"
    )


class TransformationFunctionDict(TypedDict):
    transformation_lambda_configuration: TransformationLambdaConfigurationDict
