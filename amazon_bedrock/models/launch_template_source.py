from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_parameters import LaunchParameters, LaunchParametersDict


class LaunchTemplateSource(SdkBaseModel):
    """Exactly one member is set."""

    launch_parameters: Optional[LaunchParameters] = Field(default=UNSET, alias="launchParameters")


class LaunchTemplateSourceDict(TypedDict):
    launch_parameters: NotRequired[LaunchParametersDict]
