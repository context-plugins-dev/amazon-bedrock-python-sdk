from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationModePolicyEnginesPoliciesRequest(str, Enum):
    """The validation mode for the policy update. Determines how Cedar analyzer validation results are handled during
    policy updates. FAIL_ON_ANY_FINDINGS runs the Cedar analyzer and fails the update if validation issues are detected,
    ensuring the policy conforms to the Cedar schema and tool context. IGNORE_ALL_FINDINGS runs the Cedar analyzer but
    allows updates despite validation warnings. Use FAIL_ON_ANY_FINDINGS to ensure policy correctness during updates,
    especially when modifying policy logic or conditions."""

    FAIL_ON_ANY_FINDINGS = "FAIL_ON_ANY_FINDINGS"
    IGNORE_ALL_FINDINGS = "IGNORE_ALL_FINDINGS"

    __str__ = str.__str__


ValidationModePolicyEnginesPoliciesRequestOrStr: TypeAlias = Annotated[
    ValidationModePolicyEnginesPoliciesRequest | str, open_enum_validator(ValidationModePolicyEnginesPoliciesRequest)
]
