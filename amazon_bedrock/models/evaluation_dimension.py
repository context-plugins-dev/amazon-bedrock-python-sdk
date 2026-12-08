from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dimension_rating_scale import DimensionRatingScale, DimensionRatingScaleDict


class EvaluationDimension(SdkBaseModel):
    dimension_name: str = Field(alias="dimensionName")
    """The name of the dimension. This name is unique within the evaluator and identifies the dimension's results."""

    dimension_instruction: str = Field(alias="dimensionInstruction")
    """The instruction to the evaluator model for this dimension, describing what the model should judge when scoring
    the dimension."""

    dimension_rating_scale: DimensionRatingScale = Field(alias="dimensionRatingScale")
    """Exactly one member is set."""


class EvaluationDimensionDict(TypedDict):
    dimension_name: str
    dimension_instruction: str
    dimension_rating_scale: DimensionRatingScaleDict
