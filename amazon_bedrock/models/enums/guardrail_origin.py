from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GuardrailOrigin(str, Enum):
    REQUEST = "REQUEST"
    ACCOUNT_ENFORCED = "ACCOUNT_ENFORCED"
    ORGANIZATION_ENFORCED = "ORGANIZATION_ENFORCED"

    __str__ = str.__str__


GuardrailOriginOrStr: TypeAlias = Annotated[GuardrailOrigin | str, open_enum_validator(GuardrailOrigin)]
