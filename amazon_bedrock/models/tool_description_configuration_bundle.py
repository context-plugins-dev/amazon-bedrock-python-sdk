from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .configuration_bundle_tool_entry import ConfigurationBundleToolEntry, ConfigurationBundleToolEntryDict


class ToolDescriptionConfigurationBundle(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the configuration bundle."""

    version_id: str = Field(alias="versionId")
    """The version identifier of the configuration bundle."""

    tools: list[ConfigurationBundleToolEntry]
    """The list of tool entries mapping tool names to their JSON paths within the bundle."""


class ToolDescriptionConfigurationBundleDict(TypedDict):
    bundle_arn: str
    version_id: str
    tools: list[ConfigurationBundleToolEntryDict]
