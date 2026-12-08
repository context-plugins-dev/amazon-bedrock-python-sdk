from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateProvisionedModelThroughputResponse(SdkBaseModel):
    provisioned_model_arn: str = Field(alias="provisionedModelArn")
    """The Amazon Resource Name (ARN) for this Provisioned Throughput."""


class CreateProvisionedModelThroughputResponseDict(TypedDict):
    provisioned_model_arn: str
