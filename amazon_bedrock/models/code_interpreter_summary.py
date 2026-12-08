from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_code_interpreters_api import StatusAmazonBedrockCodeInterpretersApiOrStr


class CodeInterpreterSummary(SdkBaseModel):
    code_interpreter_id: str = Field(alias="codeInterpreterId")
    """The unique identifier of the code interpreter."""

    code_interpreter_arn: str = Field(alias="codeInterpreterArn")
    """The Amazon Resource Name (ARN) of the code interpreter."""

    name: Optional[str] = UNSET
    """The name of the code interpreter."""

    description: Optional[str] = UNSET
    """The description of the code interpreter."""

    status: StatusAmazonBedrockCodeInterpretersApiOrStr
    """The current status of the code interpreter."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the code interpreter was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp when the code interpreter was last updated."""


class CodeInterpreterSummaryDict(TypedDict):
    code_interpreter_id: str
    code_interpreter_arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    status: StatusAmazonBedrockCodeInterpretersApiOrStr
    created_at: RFC3339DateTime
    last_updated_at: NotRequired[RFC3339DateTime]
