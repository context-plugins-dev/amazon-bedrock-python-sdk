from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Network(str, Enum):
    """The blockchain network for this embedded crypto wallet. Supported networks: ETHEREUM, SOLANA."""

    ETHEREUM = "ETHEREUM"
    SOLANA = "SOLANA"

    __str__ = str.__str__


NetworkOrStr: TypeAlias = Annotated[Network | str, open_enum_validator(Network)]
