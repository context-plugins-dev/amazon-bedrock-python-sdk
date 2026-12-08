from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grader_config import GraderConfig, GraderConfigDict
from .rft_hyper_parameters import RftHyperParameters, RftHyperParametersDict


class RftConfig(SdkBaseModel):
    grader_config: Optional[GraderConfig] = Field(default=UNSET, alias="graderConfig")
    """Exactly one member is set."""

    hyper_parameters: Optional[RftHyperParameters] = Field(default=UNSET, alias="hyperParameters")


class RftConfigDict(TypedDict):
    grader_config: NotRequired[GraderConfigDict]
    hyper_parameters: NotRequired[RftHyperParametersDict]
