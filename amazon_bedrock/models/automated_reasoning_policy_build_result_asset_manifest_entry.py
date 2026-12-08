from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.asset_type import AssetTypeOrStr


class AutomatedReasoningPolicyBuildResultAssetManifestEntry(SdkBaseModel):
    asset_type: AssetTypeOrStr = Field(alias="assetType")
    """The type of asset (e.g., BUILD_LOG, QUALITY_REPORT, POLICY_DEFINITION, GENERATED_TEST_CASES, POLICY_SCENARIOS,
    FIDELITY_REPORT, ASSET_MANIFEST, SOURCE_DOCUMENT)."""

    asset_name: Optional[str] = Field(default=UNSET, alias="assetName")
    """A human-readable name for the asset, if applicable. This helps identify specific documents or reports within the
    workflow results."""

    asset_id: Optional[str] = Field(default=UNSET, alias="assetId")
    """A unique identifier for the asset, if applicable. Use this ID when requesting specific assets through the API."""


class AutomatedReasoningPolicyBuildResultAssetManifestEntryDict(TypedDict):
    asset_type: AssetTypeOrStr
    asset_name: NotRequired[str]
    asset_id: NotRequired[str]
