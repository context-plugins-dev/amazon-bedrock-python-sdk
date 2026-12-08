from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BuildWorkflowTypeAmazonBedrockOperationsApi(str, Enum):
    INGEST_CONTENT = "INGEST_CONTENT"
    REFINE_POLICY = "REFINE_POLICY"
    IMPORT_POLICY = "IMPORT_POLICY"
    GENERATE_FIDELITY_REPORT = "GENERATE_FIDELITY_REPORT"
    GENERATE_POLICY_SCENARIOS = "GENERATE_POLICY_SCENARIOS"
    RESOLVE_POLICY_AMBIGUITIES = "RESOLVE_POLICY_AMBIGUITIES"
    ITERATIVELY_REFINE_POLICY = "ITERATIVELY_REFINE_POLICY"

    __str__ = str.__str__


BuildWorkflowTypeAmazonBedrockOperationsApiOrStr: TypeAlias = Annotated[
    BuildWorkflowTypeAmazonBedrockOperationsApi | str, open_enum_validator(BuildWorkflowTypeAmazonBedrockOperationsApi)
]
