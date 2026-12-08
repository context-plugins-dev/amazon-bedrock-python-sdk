from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .satisfied_condition import SatisfiedCondition, SatisfiedConditionDict


class ConditionResultEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the condition node that evaluated the conditions."""

    timestamp: RFC3339DateTime
    """The timestamp when the condition evaluation occurred."""

    satisfied_conditions: list[SatisfiedCondition] = Field(alias="satisfiedConditions")
    """A list of conditions that were satisfied during the evaluation."""


class ConditionResultEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    satisfied_conditions: list[SatisfiedConditionDict]
