from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NumericalScaleDefinition(SdkBaseModel):
    definition: str
    """The description that explains what this numerical rating represents and when it should be used."""

    value: float
    """The numerical value for this rating scale option."""

    label: str
    """The label or name that describes this numerical rating option."""


class NumericalScaleDefinitionDict(TypedDict):
    definition: str
    value: float
    label: str
