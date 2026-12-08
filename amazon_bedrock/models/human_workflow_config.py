from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HumanWorkflowConfig(SdkBaseModel):
    flow_definition_arn: str = Field(alias="flowDefinitionArn")
    """The Amazon Resource Number (ARN) for the flow definition"""

    instructions: Optional[str] = UNSET
    """Instructions for the flow definition"""


class HumanWorkflowConfigDict(TypedDict):
    flow_definition_arn: str
    instructions: NotRequired[str]
