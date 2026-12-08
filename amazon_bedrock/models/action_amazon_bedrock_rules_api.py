from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_bundle_action import ConfigurationBundleAction, ConfigurationBundleActionDict
from .route_to_target_action import RouteToTargetAction, RouteToTargetActionDict


class ActionAmazonBedrockRulesApi(SdkBaseModel):
    """Exactly one member is set."""

    configuration_bundle: Optional[ConfigurationBundleAction] = Field(default=UNSET, alias="configurationBundle")
    """Exactly one member is set."""

    route_to_target: Optional[RouteToTargetAction] = Field(default=UNSET, alias="routeToTarget")
    """Exactly one member is set."""


class ActionAmazonBedrockRulesApiDict(TypedDict):
    configuration_bundle: NotRequired[ConfigurationBundleActionDict]
    route_to_target: NotRequired[RouteToTargetActionDict]
