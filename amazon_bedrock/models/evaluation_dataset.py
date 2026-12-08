from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_dataset_location import EvaluationDatasetLocation, EvaluationDatasetLocationDict


class EvaluationDataset(SdkBaseModel):
    name: str
    """Used to specify supported built-in prompt datasets. Valid values are Builtin.Bold, Builtin.BoolQ,
    Builtin.NaturalQuestions, Builtin.Gigaword, Builtin.RealToxicityPrompts, Builtin.TriviaQA, Builtin.T-Rex,
    Builtin.WomensEcommerceClothingReviews and Builtin.Wikitext2."""

    dataset_location: Optional[EvaluationDatasetLocation] = Field(default=UNSET, alias="datasetLocation")
    """Exactly one member is set."""


class EvaluationDatasetDict(TypedDict):
    name: str
    dataset_location: NotRequired[EvaluationDatasetLocationDict]
