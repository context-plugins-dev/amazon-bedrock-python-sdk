from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MissingConnectionConfigurationFlowValidationDetails(SdkBaseModel):
    connection: str
    """The name of the connection missing configuration."""


class MissingConnectionConfigurationFlowValidationDetailsDict(TypedDict):
    connection: str
