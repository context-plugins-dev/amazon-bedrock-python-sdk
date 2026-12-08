from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnknownConnectionConditionFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection with the unknown condition."""


class UnknownConnectionConditionFlowValidationDetailsDict(TypedDict):
    connection: str
