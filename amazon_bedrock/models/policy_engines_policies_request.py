from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enforcement_mode_policy_engines_policies_request import EnforcementModePolicyEnginesPoliciesRequestOrStr
from .enums.validation_mode import ValidationModeOrStr
from .policy_definition import PolicyDefinition, PolicyDefinitionDict


class PolicyEnginesPoliciesRequest(SdkBaseModel):
    name: str
    """The customer-assigned immutable name for the policy. Must be unique within the account. This name is used for
    policy identification and cannot be changed after creation."""

    definition: PolicyDefinition
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """A human-readable description of the policy's purpose and functionality (1-4,096 characters). This helps policy
    administrators understand the policy's intent, business rules, and operational scope. Use this field to document why
    the policy exists, what business requirement it addresses, and any special considerations for maintenance. Clear
    descriptions are essential for policy governance, auditing, and troubleshooting."""

    validation_mode: Optional[ValidationModeOrStr] = Field(default=UNSET, alias="validationMode")
    """The validation mode for the policy creation. Determines how Cedar analyzer validation results are handled during
    policy creation. FAIL_ON_ANY_FINDINGS (default) runs the Cedar analyzer to validate the policy against the Cedar
    schema and tool context, failing creation if the analyzer detects any validation issues to ensure strict
    conformance. IGNORE_ALL_FINDINGS runs the Cedar analyzer but allows policy creation even if validation issues are
    detected, useful for testing or when the policy schema is evolving. Use FAIL_ON_ANY_FINDINGS for production policies
    to ensure correctness, and IGNORE_ALL_"""

    enforcement_mode: Optional[EnforcementModePolicyEnginesPoliciesRequestOrStr] = Field(
        default=UNSET, alias="enforcementMode"
    )
    """The enforcement mode for the policy. Run this policy in LOG_ONLY mode to collect data on how it affects your
    application. Once you are satisfied with the data gathered, switch the policy to ACTIVE. Defaults to ACTIVE."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure the idempotency of the request. The Amazon Web Services SDK
    automatically generates this token, so you don't need to provide it in most cases. If you retry a request with the
    same client token, the service returns the same response without creating a duplicate policy."""


class PolicyEnginesPoliciesRequestDict(TypedDict):
    name: str
    definition: PolicyDefinitionDict
    description: NotRequired[str]
    validation_mode: NotRequired[ValidationModeOrStr]
    enforcement_mode: NotRequired[EnforcementModePolicyEnginesPoliciesRequestOrStr]
    client_token: NotRequired[str]
