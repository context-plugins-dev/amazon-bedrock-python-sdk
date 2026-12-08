from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .categorical_scale_definition import CategoricalScaleDefinition, CategoricalScaleDefinitionDict
from .evaluation_dimension import EvaluationDimension, EvaluationDimensionDict
from .numerical_scale_definition import NumericalScaleDefinition, NumericalScaleDefinitionDict


class RatingScale(SdkBaseModel):
    """Exactly one member is set."""

    numerical: Optional[list[NumericalScaleDefinition]] = UNSET
    """The numerical rating scale with defined score values and descriptions for quantitative evaluation."""

    categorical: Optional[list[CategoricalScaleDefinition]] = UNSET
    """The categorical rating scale with named categories and definitions for qualitative evaluation."""

    multi_dimensional: Optional[list[EvaluationDimension]] = Field(default=UNSET, alias="multiDimensional")
    """A list of dimensions that lets an LLM-as-a-judge evaluator score several dimensions of the same target in a
    single evaluation. Each dimension has its own instruction and rating scale, and produces its own result."""


class RatingScaleDict(TypedDict):
    numerical: NotRequired[list[NumericalScaleDefinitionDict]]
    categorical: NotRequired[list[CategoricalScaleDefinitionDict]]
    multi_dimensional: NotRequired[list[EvaluationDimensionDict]]
