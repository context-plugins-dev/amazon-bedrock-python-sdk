from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssets(str, Enum):
    BUILD_LOG = "BUILD_LOG"
    QUALITY_REPORT = "QUALITY_REPORT"
    POLICY_DEFINITION = "POLICY_DEFINITION"
    GENERATED_TEST_CASES = "GENERATED_TEST_CASES"
    POLICY_SCENARIOS = "POLICY_SCENARIOS"
    FIDELITY_REPORT = "FIDELITY_REPORT"
    ASSET_MANIFEST = "ASSET_MANIFEST"
    SOURCE_DOCUMENT = "SOURCE_DOCUMENT"

    __str__ = str.__str__


AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr: TypeAlias = Annotated[
    AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssets | str,
    open_enum_validator(AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssets),
]
