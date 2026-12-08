from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyInvocationConfigurationInput(SdkBaseModel):
    topic_arn: Optional[str] = Field(default=UNSET, alias="topicArn")
    """The updated ARN of the SNS topic for job notifications."""

    payload_delivery_bucket_name: Optional[str] = Field(default=UNSET, alias="payloadDeliveryBucketName")
    """The updated S3 bucket name for event payload delivery."""


class ModifyInvocationConfigurationInputDict(TypedDict):
    topic_arn: NotRequired[str]
    payload_delivery_bucket_name: NotRequired[str]
