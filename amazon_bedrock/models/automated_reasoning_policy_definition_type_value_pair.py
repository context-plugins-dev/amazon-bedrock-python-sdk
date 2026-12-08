from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDefinitionTypeValuePair(SdkBaseModel):
    type_name: str = Field(alias="typeName")
    """The name of the custom type that contains the referenced value."""

    value_name: str = Field(alias="valueName")
    """The name of the specific value within the type."""


class AutomatedReasoningPolicyDefinitionTypeValuePairDict(TypedDict):
    type_name: str
    value_name: str
