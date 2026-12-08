from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_executions_api import StatusAmazonBedrockExecutionsApiOrStr
from .flow_execution_error import FlowExecutionError, FlowExecutionErrorDict


class GetFlowExecutionResponse(SdkBaseModel):
    execution_arn: str = Field(alias="executionArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the flow execution."""

    status: StatusAmazonBedrockExecutionsApiOrStr
    """The current status of the flow execution. Flow executions time out after 24 hours."""

    started_at: RFC3339DateTime = Field(alias="startedAt")
    """The timestamp when the flow execution started."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The timestamp when the flow execution ended. This field is only populated when the execution has completed,
    failed, timed out, or been aborted."""

    errors: Optional[list[FlowExecutionError]] = UNSET
    """A list of errors that occurred during the flow execution. Each error includes an error code, message, and the
    node where the error occurred, if applicable."""

    flow_alias_identifier: str = Field(alias="flowAliasIdentifier")
    """The unique identifier of the flow alias used for the execution."""

    flow_identifier: str = Field(alias="flowIdentifier")
    """The unique identifier of the flow."""

    flow_version: str = Field(alias="flowVersion")
    """The version of the flow used for the execution."""


class GetFlowExecutionResponseDict(TypedDict):
    execution_arn: str
    status: StatusAmazonBedrockExecutionsApiOrStr
    started_at: RFC3339DateTime
    ended_at: NotRequired[RFC3339DateTime]
    errors: NotRequired[list[FlowExecutionErrorDict]]
    flow_alias_identifier: str
    flow_identifier: str
    flow_version: str
