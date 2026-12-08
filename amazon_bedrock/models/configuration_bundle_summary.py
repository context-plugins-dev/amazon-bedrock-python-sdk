from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConfigurationBundleSummary(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the configuration bundle."""

    bundle_id: str = Field(alias="bundleId")
    """The unique identifier of the configuration bundle."""

    bundle_name: str = Field(alias="bundleName")
    """The name of the configuration bundle."""

    description: Optional[str] = UNSET
    """The description of the configuration bundle."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the configuration bundle was created."""


class ConfigurationBundleSummaryDict(TypedDict):
    bundle_arn: str
    bundle_id: str
    bundle_name: str
    description: NotRequired[str]
    created_at: NotRequired[str]
