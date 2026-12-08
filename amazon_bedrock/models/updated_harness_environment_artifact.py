from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_environment_artifact import HarnessEnvironmentArtifact, HarnessEnvironmentArtifactDict


class UpdatedHarnessEnvironmentArtifact(SdkBaseModel):
    optional_value: Optional[HarnessEnvironmentArtifact] = Field(default=UNSET, alias="optionalValue")
    """Exactly one member is set."""


class UpdatedHarnessEnvironmentArtifactDict(TypedDict):
    optional_value: NotRequired[HarnessEnvironmentArtifactDict]
