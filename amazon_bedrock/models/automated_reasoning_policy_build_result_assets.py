from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_build_log import AutomatedReasoningPolicyBuildLog, AutomatedReasoningPolicyBuildLogDict
from .automated_reasoning_policy_build_result_asset_manifest import (
    AutomatedReasoningPolicyBuildResultAssetManifest,
    AutomatedReasoningPolicyBuildResultAssetManifestDict,
)
from .automated_reasoning_policy_definition import (
    AutomatedReasoningPolicyDefinition,
    AutomatedReasoningPolicyDefinitionDict,
)
from .automated_reasoning_policy_definition_quality_report import (
    AutomatedReasoningPolicyDefinitionQualityReport,
    AutomatedReasoningPolicyDefinitionQualityReportDict,
)
from .automated_reasoning_policy_fidelity_report import (
    AutomatedReasoningPolicyFidelityReport,
    AutomatedReasoningPolicyFidelityReportDict,
)
from .automated_reasoning_policy_generated_test_cases import (
    AutomatedReasoningPolicyGeneratedTestCases,
    AutomatedReasoningPolicyGeneratedTestCasesDict,
)
from .automated_reasoning_policy_scenarios import (
    AutomatedReasoningPolicyScenarios,
    AutomatedReasoningPolicyScenariosDict,
)
from .automated_reasoning_policy_source_document import (
    AutomatedReasoningPolicySourceDocument,
    AutomatedReasoningPolicySourceDocumentDict,
)


class AutomatedReasoningPolicyBuildResultAssets(SdkBaseModel):
    """Exactly one member is set."""

    policy_definition: Optional[AutomatedReasoningPolicyDefinition] = Field(default=UNSET, alias="policyDefinition")
    quality_report: Optional[AutomatedReasoningPolicyDefinitionQualityReport] = Field(
        default=UNSET, alias="qualityReport"
    )
    build_log: Optional[AutomatedReasoningPolicyBuildLog] = Field(default=UNSET, alias="buildLog")
    generated_test_cases: Optional[AutomatedReasoningPolicyGeneratedTestCases] = Field(
        default=UNSET, alias="generatedTestCases"
    )
    policy_scenarios: Optional[AutomatedReasoningPolicyScenarios] = Field(default=UNSET, alias="policyScenarios")
    asset_manifest: Optional[AutomatedReasoningPolicyBuildResultAssetManifest] = Field(
        default=UNSET, alias="assetManifest"
    )
    document: Optional[AutomatedReasoningPolicySourceDocument] = UNSET
    fidelity_report: Optional[AutomatedReasoningPolicyFidelityReport] = Field(default=UNSET, alias="fidelityReport")


class AutomatedReasoningPolicyBuildResultAssetsDict(TypedDict):
    policy_definition: NotRequired[AutomatedReasoningPolicyDefinitionDict]
    quality_report: NotRequired[AutomatedReasoningPolicyDefinitionQualityReportDict]
    build_log: NotRequired[AutomatedReasoningPolicyBuildLogDict]
    generated_test_cases: NotRequired[AutomatedReasoningPolicyGeneratedTestCasesDict]
    policy_scenarios: NotRequired[AutomatedReasoningPolicyScenariosDict]
    asset_manifest: NotRequired[AutomatedReasoningPolicyBuildResultAssetManifestDict]
    document: NotRequired[AutomatedReasoningPolicySourceDocumentDict]
    fidelity_report: NotRequired[AutomatedReasoningPolicyFidelityReportDict]
