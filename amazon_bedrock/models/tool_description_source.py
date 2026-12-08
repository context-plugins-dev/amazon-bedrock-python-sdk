from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tool_description_configuration_bundle import (
    ToolDescriptionConfigurationBundle,
    ToolDescriptionConfigurationBundleDict,
)
from .tool_description_text_input import ToolDescriptionTextInput, ToolDescriptionTextInputDict


class ToolDescriptionSource(SdkBaseModel):
    """Exactly one member is set."""

    tool_description_text: Optional[ToolDescriptionTextInput] = Field(default=UNSET, alias="toolDescriptionText")
    configuration_bundle: Optional[ToolDescriptionConfigurationBundle] = Field(
        default=UNSET, alias="configurationBundle"
    )


class ToolDescriptionSourceDict(TypedDict):
    tool_description_text: NotRequired[ToolDescriptionTextInputDict]
    configuration_bundle: NotRequired[ToolDescriptionConfigurationBundleDict]
