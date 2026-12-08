from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UnsatisfiedConnectionConditionsFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection with unsatisfied conditions."""


class UnsatisfiedConnectionConditionsFlowValidationDetailsDict(TypedDict):
    connection: str
