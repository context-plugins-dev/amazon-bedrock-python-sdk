from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConfigurationBundleToolEntry(SdkBaseModel):
    tool_name: str = Field(alias="toolName")
    """The name of the tool."""

    tool_description_json_path: str = Field(alias="toolDescriptionJsonPath")
    """The JSON path within the configuration bundle's components that contains the tool description."""


class ConfigurationBundleToolEntryDict(TypedDict):
    tool_name: str
    tool_description_json_path: str
