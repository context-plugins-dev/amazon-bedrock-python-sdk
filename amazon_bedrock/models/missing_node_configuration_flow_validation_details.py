from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MissingNodeConfigurationFlowValidationDetails(SdkBaseModel):
    node: str
    """The name of the node missing a required configuration."""


class MissingNodeConfigurationFlowValidationDetailsDict(TypedDict):
    node: str
