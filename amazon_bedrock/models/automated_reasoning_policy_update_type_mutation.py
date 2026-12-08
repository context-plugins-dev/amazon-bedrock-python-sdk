from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_definition_type import (
    AutomatedReasoningPolicyDefinitionType,
    AutomatedReasoningPolicyDefinitionTypeDict,
)


class AutomatedReasoningPolicyUpdateTypeMutation(SdkBaseModel):
    type_: AutomatedReasoningPolicyDefinitionType = Field(alias="type")


class AutomatedReasoningPolicyUpdateTypeMutationDict(TypedDict):
    type_: AutomatedReasoningPolicyDefinitionTypeDict
