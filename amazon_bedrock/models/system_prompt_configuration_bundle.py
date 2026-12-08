from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SystemPromptConfigurationBundle(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the configuration bundle."""

    version_id: str = Field(alias="versionId")
    """The version identifier of the configuration bundle."""

    system_prompt_json_path: str = Field(alias="systemPromptJsonPath")
    """The JSON path within the configuration bundle that contains the system prompt."""


class SystemPromptConfigurationBundleDict(TypedDict):
    bundle_arn: str
    version_id: str
    system_prompt_json_path: str
