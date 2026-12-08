from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnforcementModePolicyEnginesPoliciesRequestUpdatePolicy(str, Enum):
    """The enforcement mode for the policy. Run this policy in LOG_ONLY mode to collect data on how it affects your
    application. Once you are satisfied with the data gathered, switch the policy to ACTIVE. If you omit this field, the
    policy's existing enforcement mode is unchanged."""

    ACTIVE = "ACTIVE"
    LOG_ONLY = "LOG_ONLY"

    __str__ = str.__str__


EnforcementModePolicyEnginesPoliciesRequestUpdatePolicyOrStr: TypeAlias = Annotated[
    EnforcementModePolicyEnginesPoliciesRequestUpdatePolicy | str,
    open_enum_validator(EnforcementModePolicyEnginesPoliciesRequestUpdatePolicy),
]
