from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enforcement_mode_policy_engines_policies_request_update_policy import (
    EnforcementModePolicyEnginesPoliciesRequestUpdatePolicyOrStr,
)
from .enums.validation_mode_policy_engines_policies_request import ValidationModePolicyEnginesPoliciesRequestOrStr
from .policy_definition import PolicyDefinition, PolicyDefinitionDict
from .updated_description import UpdatedDescription, UpdatedDescriptionDict


class PolicyEnginesPoliciesRequestUpdatePolicy(SdkBaseModel):
    description: Optional[UpdatedDescription] = UNSET
    definition: Optional[PolicyDefinition] = UNSET
    """Exactly one member is set."""

    validation_mode: Optional[ValidationModePolicyEnginesPoliciesRequestOrStr] = Field(
        default=UNSET, alias="validationMode"
    )
    """The validation mode for the policy update. Determines how Cedar analyzer validation results are handled during
    policy updates. FAIL_ON_ANY_FINDINGS runs the Cedar analyzer and fails the update if validation issues are detected,
    ensuring the policy conforms to the Cedar schema and tool context. IGNORE_ALL_FINDINGS runs the Cedar analyzer but
    allows updates despite validation warnings. Use FAIL_ON_ANY_FINDINGS to ensure policy correctness during updates,
    especially when modifying policy logic or conditions."""

    enforcement_mode: Optional[EnforcementModePolicyEnginesPoliciesRequestUpdatePolicyOrStr] = Field(
        default=UNSET, alias="enforcementMode"
    )
    """The enforcement mode for the policy. Run this policy in LOG_ONLY mode to collect data on how it affects your
    application. Once you are satisfied with the data gathered, switch the policy to ACTIVE. If you omit this field, the
    policy's existing enforcement mode is unchanged."""


class PolicyEnginesPoliciesRequestUpdatePolicyDict(TypedDict):
    description: NotRequired[UpdatedDescriptionDict]
    definition: NotRequired[PolicyDefinitionDict]
    validation_mode: NotRequired[ValidationModePolicyEnginesPoliciesRequestOrStr]
    enforcement_mode: NotRequired[EnforcementModePolicyEnginesPoliciesRequestUpdatePolicyOrStr]
