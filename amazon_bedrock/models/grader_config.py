from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_grader_config import LambdaGraderConfig, LambdaGraderConfigDict


class GraderConfig(SdkBaseModel):
    """Exactly one member is set."""

    lambda_grader: Optional[LambdaGraderConfig] = Field(default=UNSET, alias="lambdaGrader")


class GraderConfigDict(TypedDict):
    lambda_grader: NotRequired[LambdaGraderConfigDict]
