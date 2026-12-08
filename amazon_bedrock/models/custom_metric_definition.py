from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rating_scale_item import RatingScaleItem, RatingScaleItemDict


class CustomMetricDefinition(SdkBaseModel):
    name: str
    """The name for a custom metric. Names must be unique in your Amazon Web Services region."""

    instructions: str
    """The prompt for a custom metric that instructs the evaluator model how to rate the model or RAG source under
    evaluation."""

    rating_scale: Optional[list[RatingScaleItem]] = Field(default=UNSET, alias="ratingScale")
    """Defines the rating scale to be used for a custom metric. We recommend that you always define a ratings scale when
    creating a custom metric. If you don't define a scale, Amazon Bedrock won't be able to visually display the results
    of the evaluation in the console or calculate average values of numerical scores. For more information on specifying
    a rating scale, see Specifying an output schema (rating scale)."""


class CustomMetricDefinitionDict(TypedDict):
    name: str
    instructions: str
    rating_scale: NotRequired[list[RatingScaleItemDict]]
