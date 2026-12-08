from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .blueprint_optimization_output_configuration import (
    BlueprintOptimizationOutputConfiguration,
    BlueprintOptimizationOutputConfigurationDict,
)
from .enums.status_created import StatusCreatedOrStr


class GetBlueprintOptimizationStatusResponse(SdkBaseModel):
    status: Optional[StatusCreatedOrStr] = UNSET
    """Job Status."""

    error_type: Optional[str] = Field(default=UNSET, alias="errorType")
    """Error Type."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error Message."""

    output_configuration: Optional[BlueprintOptimizationOutputConfiguration] = Field(
        default=UNSET, alias="outputConfiguration"
    )


class GetBlueprintOptimizationStatusResponseDict(TypedDict):
    status: NotRequired[StatusCreatedOrStr]
    error_type: NotRequired[str]
    error_message: NotRequired[str]
    output_configuration: NotRequired[BlueprintOptimizationOutputConfigurationDict]
