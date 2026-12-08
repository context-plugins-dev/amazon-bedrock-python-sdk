from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.commitment_duration import CommitmentDurationOrStr
from .enums.status_amazon_bedrock_provisioned_model_throughput_api import (
    StatusAmazonBedrockProvisionedModelThroughputApiOrStr,
)


class GetProvisionedModelThroughputResponse(SdkBaseModel):
    model_units: int = Field(alias="modelUnits")
    """The number of model units allocated to this Provisioned Throughput."""

    desired_model_units: int = Field(alias="desiredModelUnits")
    """The number of model units that was requested for this Provisioned Throughput."""

    provisioned_model_name: str = Field(alias="provisionedModelName")
    """The name of the Provisioned Throughput."""

    provisioned_model_arn: str = Field(alias="provisionedModelArn")
    """The Amazon Resource Name (ARN) of the Provisioned Throughput."""

    model_arn: str = Field(alias="modelArn")
    """The Amazon Resource Name (ARN) of the model associated with this Provisioned Throughput."""

    desired_model_arn: str = Field(alias="desiredModelArn")
    """The Amazon Resource Name (ARN) of the model requested to be associated to this Provisioned Throughput. This value
    differs from the modelArn if updating hasn't completed."""

    foundation_model_arn: str = Field(alias="foundationModelArn")
    """The Amazon Resource Name (ARN) of the base model for which the Provisioned Throughput was created, or of the base
    model that the custom model for which the Provisioned Throughput was created was customized."""

    status: StatusAmazonBedrockProvisionedModelThroughputApiOrStr
    """The status of the Provisioned Throughput."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp of the creation time for this Provisioned Throughput."""

    last_modified_time: RFC3339DateTime = Field(alias="lastModifiedTime")
    """The timestamp of the last time that this Provisioned Throughput was modified."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """A failure message for any issues that occurred during creation, updating, or deletion of the Provisioned
    Throughput."""

    commitment_duration: Optional[CommitmentDurationOrStr] = Field(default=UNSET, alias="commitmentDuration")
    """Commitment duration of the Provisioned Throughput."""

    commitment_expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="commitmentExpirationTime")
    """The timestamp for when the commitment term for the Provisioned Throughput expires."""


class GetProvisionedModelThroughputResponseDict(TypedDict):
    model_units: int
    desired_model_units: int
    provisioned_model_name: str
    provisioned_model_arn: str
    model_arn: str
    desired_model_arn: str
    foundation_model_arn: str
    status: StatusAmazonBedrockProvisionedModelThroughputApiOrStr
    creation_time: RFC3339DateTime
    last_modified_time: RFC3339DateTime
    failure_message: NotRequired[str]
    commitment_duration: NotRequired[CommitmentDurationOrStr]
    commitment_expiration_time: NotRequired[RFC3339DateTime]
