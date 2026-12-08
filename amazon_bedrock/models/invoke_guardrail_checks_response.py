from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .guardrail_checks_results import GuardrailChecksResults, GuardrailChecksResultsDict
from .guardrail_checks_usage_results import GuardrailChecksUsageResults, GuardrailChecksUsageResultsDict


class InvokeGuardrailChecksResponse(SdkBaseModel):
    results: GuardrailChecksResults
    usage: GuardrailChecksUsageResults


class InvokeGuardrailChecksResponseDict(TypedDict):
    results: GuardrailChecksResultsDict
    usage: GuardrailChecksUsageResultsDict
