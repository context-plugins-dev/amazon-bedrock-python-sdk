from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .system_prompt_configuration_bundle import SystemPromptConfigurationBundle, SystemPromptConfigurationBundleDict


class SystemPromptConfig(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The system prompt text provided inline."""

    configuration_bundle: Optional[SystemPromptConfigurationBundle] = Field(default=UNSET, alias="configurationBundle")


class SystemPromptConfigDict(TypedDict):
    text: NotRequired[str]
    configuration_bundle: NotRequired[SystemPromptConfigurationBundleDict]
