from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_output_config import (
    BedrockAgentcoreControlOutputConfig,
    BedrockAgentcoreControlOutputConfigDict,
)
from .enums.execution_status_amazon_bedrock_online_evaluation_configs_api import (
    ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApiOrStr,
)
from .enums.status_amazon_bedrock_online_evaluation_configs_api import (
    StatusAmazonBedrockOnlineEvaluationConfigsApiOrStr,
)


class CreateOnlineEvaluationConfigResponse(SdkBaseModel):
    online_evaluation_config_arn: str = Field(alias="onlineEvaluationConfigArn")
    """The Amazon Resource Name (ARN) of the created online evaluation configuration."""

    online_evaluation_config_id: str = Field(alias="onlineEvaluationConfigId")
    """The unique identifier of the created online evaluation configuration."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the online evaluation configuration was created."""

    output_config: Optional[BedrockAgentcoreControlOutputConfig] = Field(default=UNSET, alias="outputConfig")
    status: StatusAmazonBedrockOnlineEvaluationConfigsApiOrStr
    """The status of the online evaluation configuration."""

    execution_status: ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApiOrStr = Field(alias="executionStatus")
    """The execution status indicating whether the online evaluation is currently running."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for failure if the online evaluation configuration creation or execution failed."""


class CreateOnlineEvaluationConfigResponseDict(TypedDict):
    online_evaluation_config_arn: str
    online_evaluation_config_id: str
    created_at: str
    output_config: NotRequired[BedrockAgentcoreControlOutputConfigDict]
    status: StatusAmazonBedrockOnlineEvaluationConfigsApiOrStr
    execution_status: ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApiOrStr
    failure_reason: NotRequired[str]
