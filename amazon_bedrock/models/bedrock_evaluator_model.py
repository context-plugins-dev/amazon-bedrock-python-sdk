from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockEvaluatorModel(SdkBaseModel):
    model_identifier: str = Field(alias="modelIdentifier")
    """The Amazon Resource Name (ARN) of the evaluator model used used in knowledge base evaluation job or in model
    evaluation job that use a model as judge."""


class BedrockEvaluatorModelDict(TypedDict):
    model_identifier: str
