from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_automated_reasoning_impossible_finding import (
    GuardrailAutomatedReasoningImpossibleFinding,
    GuardrailAutomatedReasoningImpossibleFindingDict,
)
from .guardrail_automated_reasoning_invalid_finding import (
    GuardrailAutomatedReasoningInvalidFinding,
    GuardrailAutomatedReasoningInvalidFindingDict,
)
from .guardrail_automated_reasoning_satisfiable_finding import (
    GuardrailAutomatedReasoningSatisfiableFinding,
    GuardrailAutomatedReasoningSatisfiableFindingDict,
)
from .guardrail_automated_reasoning_translation_ambiguous_finding import (
    GuardrailAutomatedReasoningTranslationAmbiguousFinding,
    GuardrailAutomatedReasoningTranslationAmbiguousFindingDict,
)
from .guardrail_automated_reasoning_valid_finding import (
    GuardrailAutomatedReasoningValidFinding,
    GuardrailAutomatedReasoningValidFindingDict,
)


class GuardrailAutomatedReasoningFinding(SdkBaseModel):
    """Exactly one member is set."""

    valid: Optional[GuardrailAutomatedReasoningValidFinding] = UNSET
    invalid: Optional[GuardrailAutomatedReasoningInvalidFinding] = UNSET
    satisfiable: Optional[GuardrailAutomatedReasoningSatisfiableFinding] = UNSET
    impossible: Optional[GuardrailAutomatedReasoningImpossibleFinding] = UNSET
    translation_ambiguous: Optional[GuardrailAutomatedReasoningTranslationAmbiguousFinding] = Field(
        default=UNSET, alias="translationAmbiguous"
    )
    too_complex: Optional[dict[str, Any]] = Field(default=UNSET, alias="tooComplex")
    no_translations: Optional[dict[str, Any]] = Field(default=UNSET, alias="noTranslations")


class GuardrailAutomatedReasoningFindingDict(TypedDict):
    valid: NotRequired[GuardrailAutomatedReasoningValidFindingDict]
    invalid: NotRequired[GuardrailAutomatedReasoningInvalidFindingDict]
    satisfiable: NotRequired[GuardrailAutomatedReasoningSatisfiableFindingDict]
    impossible: NotRequired[GuardrailAutomatedReasoningImpossibleFindingDict]
    translation_ambiguous: NotRequired[GuardrailAutomatedReasoningTranslationAmbiguousFindingDict]
    too_complex: NotRequired[dict[str, Any]]
    no_translations: NotRequired[dict[str, Any]]
