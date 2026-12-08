from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MissingDefaultConditionFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node missing the default condition."""


class MissingDefaultConditionFlowValidationDetailsDict(TypedDict):
    node: str
