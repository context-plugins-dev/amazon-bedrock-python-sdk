from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TierNameVariantQbtufm(str, Enum):
    """The tier that your guardrail uses for contextual grounding. Valid values include: CLASSIC tier – Provides
    established contextual grounding functionality supporting English, French, and Spanish languages. STANDARD tier –
    Provides a more robust solution than the CLASSIC tier, with support for reasoning, conversational content and more
    comprehensive language support. This tier requires that your guardrail use cross-Region inference."""

    CLASSIC = "CLASSIC"
    STANDARD = "STANDARD"

    __str__ = str.__str__


TierNameVariantQbtufmOrStr: TypeAlias = Annotated[
    TierNameVariantQbtufm | str, open_enum_validator(TierNameVariantQbtufm)
]
