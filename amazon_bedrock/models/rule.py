from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict
from .sampling_config import SamplingConfig, SamplingConfigDict
from .session_config import SessionConfig, SessionConfigDict


class Rule(SdkBaseModel):
    sampling_config: SamplingConfig = Field(alias="samplingConfig")
    filters: Optional[list[Filter]] = UNSET
    """The list of filters that determine which agent traces should be included in the evaluation based on trace
    properties."""

    session_config: Optional[SessionConfig] = Field(default=UNSET, alias="sessionConfig")


class RuleDict(TypedDict):
    sampling_config: SamplingConfigDict
    filters: NotRequired[list[FilterDict]]
    session_config: NotRequired[SessionConfigDict]
