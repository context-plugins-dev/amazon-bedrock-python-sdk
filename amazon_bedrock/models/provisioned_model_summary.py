from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.commitment_duration_provisioned_model_summary import CommitmentDurationProvisionedModelSummaryOrStr
from .enums.status_amazon_bedrock_provisioned_model_throughput_api import (
    StatusAmazonBedrockProvisionedModelThroughputApiOrStr,
)


class ProvisionedModelSummary(SdkBaseModel):
    provisioned_model_name: str = Field(alias="provisionedModelName")
    """The name of the Provisioned Throughput."""

    provisioned_model_arn: str = Field(alias="provisionedModelArn")
    """The Amazon Resource Name (ARN) of the Provisioned Throughput."""

    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the model associated with the Provisioned Throughput."""

    desired_model_arn: str = Field(alias="desiredModelArn")
    """The Amazon Resource Name (ARN) of the model requested to be associated to this Provisioned Throughput. This value
    differs from the modelArn if updating hasn't completed."""

    foundation_model_arn: str = Field(alias="foundationModelArn")
    """The Amazon Resource Name (ARN) of the base model for which the Provisioned Throughput was created, or of the base
    model that the custom model for which the Provisioned Throughput was created was customized."""

    model_units: int = Field(alias="modelUnits")
    """The number of model units allocated to the Provisioned Throughput."""

    desired_model_units: int = Field(alias="desiredModelUnits")
    """The number of model units that was requested to be allocated to the Provisioned Throughput."""

    status: StatusAmazonBedrockProvisionedModelThroughputApiOrStr
    """The status of the Provisioned Throughput."""

    commitment_duration: Optional[CommitmentDurationProvisionedModelSummaryOrStr] = Field(
        default=UNSET, alias="commitmentDuration"
    )
    """The duration for which the Provisioned Throughput was committed."""

    commitment_expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="commitmentExpirationTime")
    """The timestamp for when the commitment term of the Provisioned Throughput expires."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time that the Provisioned Throughput was created."""

    last_modified_time: RFC3339DateTime = Field(alias="lastModifiedTime")
    """The time that the Provisioned Throughput was last modified."""


class ProvisionedModelSummaryDict(TypedDict):
    provisioned_model_name: str
    provisioned_model_arn: str
    model_arn: str
    desired_model_arn: str
    foundation_model_arn: str
    model_units: int
    desired_model_units: int
    status: StatusAmazonBedrockProvisionedModelThroughputApiOrStr
    commitment_duration: NotRequired[CommitmentDurationProvisionedModelSummaryOrStr]
    commitment_expiration_time: NotRequired[RFC3339DateTime]
    creation_time: RFC3339DateTime
    last_modified_time: RFC3339DateTime
