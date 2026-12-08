from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .async_invoke_output_data_config import AsyncInvokeOutputDataConfig, AsyncInvokeOutputDataConfigDict
from .enums.status_amazon_bedrock_async_invoke_api import StatusAmazonBedrockAsyncInvokeApiOrStr


class AsyncInvokeSummary(SdkBaseModel):
    invocation_arn: str = Field(alias="invocationArn")
    """The invocation's ARN."""

    model_arn: str = Field(alias="modelArn")
    """The invoked model's ARN."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """The invocation's idempotency token."""

    status: Optional[StatusAmazonBedrockAsyncInvokeApiOrStr] = UNSET
    """The invocation's status."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """An error message."""

    submit_time: RFC3339DateTime = Field(alias="submitTime")
    """When the invocation was submitted."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """When the invocation was last modified."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """When the invocation ended."""

    output_data_config: AsyncInvokeOutputDataConfig = Field(alias="outputDataConfig")
    """Exactly one member is set."""


class AsyncInvokeSummaryDict(TypedDict):
    invocation_arn: str
    model_arn: str
    client_request_token: NotRequired[str]
    status: NotRequired[StatusAmazonBedrockAsyncInvokeApiOrStr]
    failure_message: NotRequired[str]
    submit_time: RFC3339DateTime
    last_modified_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    output_data_config: AsyncInvokeOutputDataConfigDict
