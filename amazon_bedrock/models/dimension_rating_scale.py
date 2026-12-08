from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .categorical_scale_definition import CategoricalScaleDefinition, CategoricalScaleDefinitionDict
from .numerical_scale_definition import NumericalScaleDefinition, NumericalScaleDefinitionDict


class DimensionRatingScale(SdkBaseModel):
    """Exactly one member is set."""

    numerical: Optional[list[NumericalScaleDefinition]] = UNSET
    """The numerical rating scale with defined score values and descriptions for quantitative evaluation of the
    dimension."""

    categorical: Optional[list[CategoricalScaleDefinition]] = UNSET
    """The categorical rating scale with named categories and definitions for qualitative evaluation of the
    dimension."""


class DimensionRatingScaleDict(TypedDict):
    numerical: NotRequired[list[NumericalScaleDefinitionDict]]
    categorical: NotRequired[list[CategoricalScaleDefinitionDict]]
