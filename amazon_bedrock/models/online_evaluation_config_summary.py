from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .clustering_config import ClusteringConfig, ClusteringConfigDict
from .enums.execution_status_amazon_bedrock_online_evaluation_configs_api import (
    ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApiOrStr,
)
from .enums.status_amazon_bedrock_online_evaluation_configs_api import (
    StatusAmazonBedrockOnlineEvaluationConfigsApiOrStr,
)
from .insight import Insight, InsightDict


class OnlineEvaluationConfigSummary(SdkBaseModel):
    online_evaluation_config_arn: str = Field(alias="onlineEvaluationConfigArn")
    """The Amazon Resource Name (ARN) of the online evaluation configuration."""

    online_evaluation_config_id: str = Field(alias="onlineEvaluationConfigId")
    """The unique identifier of the online evaluation configuration."""

    online_evaluation_config_name: str = Field(alias="onlineEvaluationConfigName")
    """The name of the online evaluation configuration."""

    description: Optional[str] = UNSET
    """The description of the online evaluation configuration."""

    status: StatusAmazonBedrockOnlineEvaluationConfigsApiOrStr
    """The status of the online evaluation configuration."""

    execution_status: ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApiOrStr = Field(alias="executionStatus")
    """The execution status indicating whether the online evaluation is currently running."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the online evaluation configuration was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the online evaluation configuration was last updated."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for failure if the online evaluation configuration execution failed."""

    insights: Optional[list[Insight]] = UNSET
    """The list of insight types configured for this evaluation."""

    clustering_config: Optional[ClusteringConfig] = Field(default=UNSET, alias="clusteringConfig")


class OnlineEvaluationConfigSummaryDict(TypedDict):
    online_evaluation_config_arn: str
    online_evaluation_config_id: str
    online_evaluation_config_name: str
    description: NotRequired[str]
    status: StatusAmazonBedrockOnlineEvaluationConfigsApiOrStr
    execution_status: ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApiOrStr
    created_at: str
    updated_at: str
    failure_reason: NotRequired[str]
    insights: NotRequired[list[InsightDict]]
    clustering_config: NotRequired[ClusteringConfigDict]
