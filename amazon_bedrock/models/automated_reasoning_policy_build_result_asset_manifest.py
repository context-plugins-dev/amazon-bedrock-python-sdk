from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_build_result_asset_manifest_entry import (
    AutomatedReasoningPolicyBuildResultAssetManifestEntry,
    AutomatedReasoningPolicyBuildResultAssetManifestEntryDict,
)


class AutomatedReasoningPolicyBuildResultAssetManifest(SdkBaseModel):
    entries: list[AutomatedReasoningPolicyBuildResultAssetManifestEntry]
    """The list of asset entries in the manifest, each describing an available artifact that can be retrieved."""


class AutomatedReasoningPolicyBuildResultAssetManifestDict(TypedDict):
    entries: list[AutomatedReasoningPolicyBuildResultAssetManifestEntryDict]
