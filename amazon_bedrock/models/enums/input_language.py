from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputLanguage(str, Enum):
    EN = "EN"
    DE = "DE"
    ES = "ES"
    FR = "FR"
    IT = "IT"
    PT = "PT"
    JA = "JA"
    KO = "KO"
    CN = "CN"
    TW = "TW"
    HK = "HK"

    __str__ = str.__str__


InputLanguageOrStr: TypeAlias = Annotated[InputLanguage | str, open_enum_validator(InputLanguage)]
