from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_transform_configuration import LambdaTransformConfiguration, LambdaTransformConfigurationDict


class CustomTransformConfiguration(SdkBaseModel):
    lambda_: Optional[LambdaTransformConfiguration] = Field(default=UNSET, alias="lambda")


class CustomTransformConfigurationDict(TypedDict):
    lambda_: NotRequired[LambdaTransformConfigurationDict]
