from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.custom_control_amazon_bedrock_agents_api import CustomControlAmazonBedrockAgentsApiOrStr


class BedrockAgentRuntimeActionGroupExecutor(SdkBaseModel):
    """Exactly one member is set."""

    lambda_: Optional[str] = Field(default=UNSET, alias="lambda")
    """The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon
    invoking the action."""

    custom_control: Optional[CustomControlAmazonBedrockAgentsApiOrStr] = Field(default=UNSET, alias="customControl")
    """To return the action group invocation results directly in the InvokeInlineAgent response, specify
    RETURN_CONTROL."""


class BedrockAgentRuntimeActionGroupExecutorDict(TypedDict):
    lambda_: NotRequired[str]
    custom_control: NotRequired[CustomControlAmazonBedrockAgentsApiOrStr]
