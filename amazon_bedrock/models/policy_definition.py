from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cedar_policy import CedarPolicy, CedarPolicyDict
from .policy_generation_details import PolicyGenerationDetails, PolicyGenerationDetailsDict
from .policy_statement import PolicyStatement, PolicyStatementDict


class PolicyDefinition(SdkBaseModel):
    """Exactly one member is set."""

    cedar: Optional[CedarPolicy] = UNSET
    policy_generation: Optional[PolicyGenerationDetails] = Field(default=UNSET, alias="policyGeneration")
    policy: Optional[PolicyStatement] = UNSET


class PolicyDefinitionDict(TypedDict):
    cedar: NotRequired[CedarPolicyDict]
    policy_generation: NotRequired[PolicyGenerationDetailsDict]
    policy: NotRequired[PolicyStatementDict]
