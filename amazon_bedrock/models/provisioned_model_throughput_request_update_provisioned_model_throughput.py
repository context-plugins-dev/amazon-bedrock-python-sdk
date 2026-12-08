from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProvisionedModelThroughputRequestUpdateProvisionedModelThroughput(SdkBaseModel):
    desired_provisioned_model_name: Optional[str] = Field(default=UNSET, alias="desiredProvisionedModelName")
    """The new name for this Provisioned Throughput."""

    desired_model_id: Optional[str] = Field(default=UNSET, alias="desiredModelId")
    """The Amazon Resource Name (ARN) of the new model to associate with this Provisioned Throughput. You can't specify
    this field if this Provisioned Throughput is associated with a base model. If this Provisioned Throughput is
    associated with a custom model, you can specify one of the following options: The base model from which the custom
    model was customized. Another custom model that was customized from the same base model as the custom model."""


class ProvisionedModelThroughputRequestUpdateProvisionedModelThroughputDict(TypedDict):
    desired_provisioned_model_name: NotRequired[str]
    desired_model_id: NotRequired[str]
