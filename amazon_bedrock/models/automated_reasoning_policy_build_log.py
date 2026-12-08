from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_build_log_entry import (
    AutomatedReasoningPolicyBuildLogEntry,
    AutomatedReasoningPolicyBuildLogEntryDict,
)


class AutomatedReasoningPolicyBuildLog(SdkBaseModel):
    entries: list[AutomatedReasoningPolicyBuildLogEntry]
    """A list of log entries documenting each step in the policy build process, including timestamps, status, and
    detailed messages."""


class AutomatedReasoningPolicyBuildLogDict(TypedDict):
    entries: list[AutomatedReasoningPolicyBuildLogEntryDict]
