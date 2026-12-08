from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvocationConfigurationInput(SdkBaseModel):
    topic_arn: str = Field(alias="topicArn")
    """The ARN of the SNS topic for job notifications."""

    payload_delivery_bucket_name: str = Field(alias="payloadDeliveryBucketName")
    """The S3 bucket name for event payload delivery."""


class InvocationConfigurationInputDict(TypedDict):
    topic_arn: str
    payload_delivery_bucket_name: str
