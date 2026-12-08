from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.mode import ModeOrStr


class GatewayPolicyEngineConfiguration(SdkBaseModel):
    arn: str
    """The ARN of the policy engine. The policy engine contains Cedar or Dogwood policies that define fine-grained
    authorization rules specifying who can perform what actions on which resources as agents interact through the
    gateway."""

    mode: ModeOrStr
    """The enforcement mode for the policy engine. Valid values include: LOG_ONLY - The policy engine evaluates each
    action against your policies and adds traces on whether tool calls would be allowed or denied, but does not enforce
    the decision. Use this mode to test and validate policies before enabling enforcement. ENFORCE - The policy engine
    evaluates actions against your policies and enforces decisions by allowing or denying agent operations. Test and
    validate policies in LOG_ONLY mode before enabling enforcement to avoid unintended denials or adversely affecting
    production traffic."""


class GatewayPolicyEngineConfigurationDict(TypedDict):
    arn: str
    mode: ModeOrStr
