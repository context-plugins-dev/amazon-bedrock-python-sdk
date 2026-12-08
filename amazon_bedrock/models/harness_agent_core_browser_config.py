from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessAgentCoreBrowserConfig(SdkBaseModel):
    browser_arn: Optional[str] = Field(default=UNSET, alias="browserArn")
    """If not populated, the built-in Browser ARN is used."""


class HarnessAgentCoreBrowserConfigDict(TypedDict):
    browser_arn: NotRequired[str]
