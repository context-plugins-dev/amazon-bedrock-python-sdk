from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssetType(str, Enum):
    """The type of asset (e.g., BUILD_LOG, QUALITY_REPORT, POLICY_DEFINITION, GENERATED_TEST_CASES, POLICY_SCENARIOS,
    FIDELITY_REPORT, ASSET_MANIFEST, SOURCE_DOCUMENT)."""

    BUILD_LOG = "BUILD_LOG"
    QUALITY_REPORT = "QUALITY_REPORT"
    POLICY_DEFINITION = "POLICY_DEFINITION"
    GENERATED_TEST_CASES = "GENERATED_TEST_CASES"
    POLICY_SCENARIOS = "POLICY_SCENARIOS"
    FIDELITY_REPORT = "FIDELITY_REPORT"
    ASSET_MANIFEST = "ASSET_MANIFEST"
    SOURCE_DOCUMENT = "SOURCE_DOCUMENT"

    __str__ = str.__str__


AssetTypeOrStr: TypeAlias = Annotated[AssetType | str, open_enum_validator(AssetType)]
