from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_code_interpreters_api import StatusAmazonBedrockCodeInterpretersApiOrStr


class CreateCodeInterpreterResponse(SdkBaseModel):
    code_interpreter_id: str = Field(alias="codeInterpreterId")
    """The unique identifier of the created code interpreter."""

    code_interpreter_arn: str = Field(alias="codeInterpreterArn")
    """The Amazon Resource Name (ARN) of the created code interpreter."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the code interpreter was created."""

    status: StatusAmazonBedrockCodeInterpretersApiOrStr
    """The current status of the code interpreter."""


class CreateCodeInterpreterResponseDict(TypedDict):
    code_interpreter_id: str
    code_interpreter_arn: str
    created_at: RFC3339DateTime
    status: StatusAmazonBedrockCodeInterpretersApiOrStr
