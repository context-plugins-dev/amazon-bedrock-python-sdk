from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TierNameVariantOjbwco(str, Enum):
    """The tier that your guardrail uses for content filters. Valid values include: CLASSIC tier – Provides established
    guardrails functionality supporting English, French, and Spanish languages. STANDARD tier – Provides a more robust
    solution than the CLASSIC tier and has more comprehensive language support. This tier requires that your guardrail
    use cross-Region inference."""

    CLASSIC = "CLASSIC"
    STANDARD = "STANDARD"

    __str__ = str.__str__


TierNameVariantOjbwcoOrStr: TypeAlias = Annotated[
    TierNameVariantOjbwco | str, open_enum_validator(TierNameVariantOjbwco)
]
