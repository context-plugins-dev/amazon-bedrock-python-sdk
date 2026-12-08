from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_check_impossible_finding import (
    AutomatedReasoningCheckImpossibleFinding,
    AutomatedReasoningCheckImpossibleFindingDict,
)
from .automated_reasoning_check_invalid_finding import (
    AutomatedReasoningCheckInvalidFinding,
    AutomatedReasoningCheckInvalidFindingDict,
)
from .automated_reasoning_check_satisfiable_finding import (
    AutomatedReasoningCheckSatisfiableFinding,
    AutomatedReasoningCheckSatisfiableFindingDict,
)
from .automated_reasoning_check_translation_ambiguous_finding import (
    AutomatedReasoningCheckTranslationAmbiguousFinding,
    AutomatedReasoningCheckTranslationAmbiguousFindingDict,
)
from .automated_reasoning_check_valid_finding import (
    AutomatedReasoningCheckValidFinding,
    AutomatedReasoningCheckValidFindingDict,
)


class AutomatedReasoningCheckFinding(SdkBaseModel):
    """Exactly one member is set."""

    valid: Optional[AutomatedReasoningCheckValidFinding] = UNSET
    invalid: Optional[AutomatedReasoningCheckInvalidFinding] = UNSET
    satisfiable: Optional[AutomatedReasoningCheckSatisfiableFinding] = UNSET
    impossible: Optional[AutomatedReasoningCheckImpossibleFinding] = UNSET
    translation_ambiguous: Optional[AutomatedReasoningCheckTranslationAmbiguousFinding] = Field(
        default=UNSET, alias="translationAmbiguous"
    )
    too_complex: Optional[dict[str, Any]] = Field(default=UNSET, alias="tooComplex")
    no_translations: Optional[dict[str, Any]] = Field(default=UNSET, alias="noTranslations")


class AutomatedReasoningCheckFindingDict(TypedDict):
    valid: NotRequired[AutomatedReasoningCheckValidFindingDict]
    invalid: NotRequired[AutomatedReasoningCheckInvalidFindingDict]
    satisfiable: NotRequired[AutomatedReasoningCheckSatisfiableFindingDict]
    impossible: NotRequired[AutomatedReasoningCheckImpossibleFindingDict]
    translation_ambiguous: NotRequired[AutomatedReasoningCheckTranslationAmbiguousFindingDict]
    too_complex: NotRequired[dict[str, Any]]
    no_translations: NotRequired[dict[str, Any]]
