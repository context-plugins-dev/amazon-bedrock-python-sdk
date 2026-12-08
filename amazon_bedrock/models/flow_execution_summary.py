from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_executions_api import StatusAmazonBedrockExecutionsApiOrStr


class FlowExecutionSummary(SdkBaseModel):
    execution_arn: str = Field(alias="executionArn")
    """The Amazon Resource Name (ARN) that uniquely identifies the flow execution."""

    flow_alias_identifier: str = Field(alias="flowAliasIdentifier")
    """The unique identifier of the flow alias used for the execution."""

    flow_identifier: str = Field(alias="flowIdentifier")
    """The unique identifier of the flow."""

    flow_version: str = Field(alias="flowVersion")
    """The version of the flow used for the execution."""

    status: StatusAmazonBedrockExecutionsApiOrStr
    """The current status of the flow execution. Flow executions time out after 24 hours."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the flow execution was created."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The timestamp when the flow execution ended. This field is only populated when the execution has completed,
    failed, timed out, or been aborted."""


class FlowExecutionSummaryDict(TypedDict):
    execution_arn: str
    flow_alias_identifier: str
    flow_identifier: str
    flow_version: str
    status: StatusAmazonBedrockExecutionsApiOrStr
    created_at: RFC3339DateTime
    ended_at: NotRequired[RFC3339DateTime]
