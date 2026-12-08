from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessAgentCoreCodeInterpreterConfig(SdkBaseModel):
    code_interpreter_arn: Optional[str] = Field(default=UNSET, alias="codeInterpreterArn")
    """If not populated, the built-in Code Interpreter ARN is used."""


class HarnessAgentCoreCodeInterpreterConfigDict(TypedDict):
    code_interpreter_arn: NotRequired[str]
