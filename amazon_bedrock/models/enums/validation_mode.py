from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationMode(str, Enum):
    """The validation mode for the policy creation. Determines how Cedar analyzer validation results are handled during
    policy creation. FAIL_ON_ANY_FINDINGS (default) runs the Cedar analyzer to validate the policy against the Cedar
    schema and tool context, failing creation if the analyzer detects any validation issues to ensure strict
    conformance. IGNORE_ALL_FINDINGS runs the Cedar analyzer but allows policy creation even if validation issues are
    detected, useful for testing or when the policy schema is evolving. Use FAIL_ON_ANY_FINDINGS for production policies
    to ensure correctness, and IGNORE_ALL_"""

    FAIL_ON_ANY_FINDINGS = "FAIL_ON_ANY_FINDINGS"
    IGNORE_ALL_FINDINGS = "IGNORE_ALL_FINDINGS"

    __str__ = str.__str__


ValidationModeOrStr: TypeAlias = Annotated[ValidationMode | str, open_enum_validator(ValidationMode)]
