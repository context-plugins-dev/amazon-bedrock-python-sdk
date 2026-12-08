from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CategoricalScaleDefinition(SdkBaseModel):
    definition: str
    """The description that explains what this categorical rating represents and when it should be used."""

    label: str
    """The label or name of this categorical rating option."""


class CategoricalScaleDefinitionDict(TypedDict):
    definition: str
    label: str
