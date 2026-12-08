from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Chain(str, Enum):
    """The specific blockchain chain."""

    BASE = "BASE"
    BASE_SEPOLIA = "BASE_SEPOLIA"
    ETHEREUM = "ETHEREUM"
    SOLANA = "SOLANA"
    SOLANA_DEVNET = "SOLANA_DEVNET"

    __str__ = str.__str__


ChainOrStr: TypeAlias = Annotated[Chain | str, open_enum_validator(Chain)]
