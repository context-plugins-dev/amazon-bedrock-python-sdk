from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FlowTraceCondition(SdkBaseModel):
    condition_name: str = Field(alias="conditionName")
    """The name of the condition."""


class FlowTraceConditionDict(TypedDict):
    condition_name: str
