from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StaticOverride(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the configuration bundle to apply."""

    bundle_version: str = Field(alias="bundleVersion")
    """The version of the configuration bundle to apply."""


class StaticOverrideDict(TypedDict):
    bundle_arn: str
    bundle_version: str
