from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RecommendationResultConfigurationBundle(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the configuration bundle."""

    version_id: str = Field(alias="versionId")
    """The version identifier of the configuration bundle containing the recommendation."""


class RecommendationResultConfigurationBundleDict(TypedDict):
    bundle_arn: str
    version_id: str
