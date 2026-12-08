from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.commitment_duration_provisioned_model_throughput_request import (
    CommitmentDurationProvisionedModelThroughputRequestOrStr,
)
from .tag_model import TagModel, TagModelDict


class ProvisionedModelThroughputRequest(SdkBaseModel):
    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information,
    see Ensuring idempotency in the Amazon S3 User Guide."""

    model_units: int = Field(alias="modelUnits")
    """Number of model units to allocate. A model unit delivers a specific throughput level for the specified model. The
    throughput level of a model unit specifies the total number of input and output tokens that it can process and
    generate within a span of one minute. By default, your account has no model units for purchasing Provisioned
    Throughputs with commitment. You must first visit the Amazon Web Services support center to request MUs. For model
    unit quotas, see Provisioned Throughput quotas in the Amazon Bedrock User Guide. For more information about what an
    MU specifies, contact your Amazon W"""

    provisioned_model_name: str = Field(alias="provisionedModelName")
    """The name for this Provisioned Throughput."""

    model_id: str = Field(alias="modelId")
    """The Amazon Resource Name (ARN) or name of the model to associate with this Provisioned Throughput. For a list of
    models for which you can purchase Provisioned Throughput, see Amazon Bedrock model IDs for purchasing Provisioned
    Throughput in the Amazon Bedrock User Guide."""

    commitment_duration: Optional[CommitmentDurationProvisionedModelThroughputRequestOrStr] = Field(
        default=UNSET, alias="commitmentDuration"
    )
    """The commitment duration requested for the Provisioned Throughput. Billing occurs hourly and is discounted for
    longer commitment terms. To request a no-commit Provisioned Throughput, omit this field. Custom models support all
    levels of commitment. To see which base models support no commitment, see Supported regions and models for
    Provisioned Throughput in the Amazon Bedrock User Guide"""

    tags: Optional[list[TagModel]] = UNSET
    """Tags to associate with this Provisioned Throughput."""


class ProvisionedModelThroughputRequestDict(TypedDict):
    client_request_token: NotRequired[str]
    model_units: int
    provisioned_model_name: str
    model_id: str
    commitment_duration: NotRequired[CommitmentDurationProvisionedModelThroughputRequestOrStr]
    tags: NotRequired[list[TagModelDict]]
