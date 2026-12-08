from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .distillation_config import DistillationConfig, DistillationConfigDict
from .rft_config import RftConfig, RftConfigDict


class CustomizationConfig(SdkBaseModel):
    """Exactly one member is set."""

    distillation_config: Optional[DistillationConfig] = Field(default=UNSET, alias="distillationConfig")
    rft_config: Optional[RftConfig] = Field(default=UNSET, alias="rftConfig")


class CustomizationConfigDict(TypedDict):
    distillation_config: NotRequired[DistillationConfigDict]
    rft_config: NotRequired[RftConfigDict]
