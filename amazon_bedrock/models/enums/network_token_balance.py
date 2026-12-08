from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTokenBalance(str, Enum):
    """The blockchain network family (ETHEREUM or SOLANA)."""

    ETHEREUM = "ETHEREUM"
    SOLANA = "SOLANA"

    __str__ = str.__str__


NetworkTokenBalanceOrStr: TypeAlias = Annotated[NetworkTokenBalance | str, open_enum_validator(NetworkTokenBalance)]
