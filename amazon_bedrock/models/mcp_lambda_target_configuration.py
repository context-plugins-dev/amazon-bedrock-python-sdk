from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tool_schema import ToolSchema, ToolSchemaDict


class McpLambdaTargetConfiguration(SdkBaseModel):
    lambda_arn: str = Field(alias="lambdaArn")
    """The Amazon Resource Name (ARN) of the Lambda function. This function is invoked by the gateway to communicate
    with the target."""

    tool_schema: ToolSchema = Field(alias="toolSchema")
    """Exactly one member is set."""


class McpLambdaTargetConfigurationDict(TypedDict):
    lambda_arn: str
    tool_schema: ToolSchemaDict
