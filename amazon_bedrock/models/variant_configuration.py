from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_bundle_ref import ConfigurationBundleRef, ConfigurationBundleRefDict
from .target_ref import TargetRef, TargetRefDict


class VariantConfiguration(SdkBaseModel):
    configuration_bundle: Optional[ConfigurationBundleRef] = Field(default=UNSET, alias="configurationBundle")
    target: Optional[TargetRef] = UNSET


class VariantConfigurationDict(TypedDict):
    configuration_bundle: NotRequired[ConfigurationBundleRefDict]
    target: NotRequired[TargetRefDict]
