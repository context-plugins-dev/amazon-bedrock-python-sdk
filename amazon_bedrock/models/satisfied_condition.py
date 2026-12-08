from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SatisfiedCondition(SdkBaseModel):
    condition_name: str = Field(alias="conditionName")
    """The name of the condition that was satisfied."""


class SatisfiedConditionDict(TypedDict):
    condition_name: str
