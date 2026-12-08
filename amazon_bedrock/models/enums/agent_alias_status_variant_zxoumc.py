from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AgentAliasStatusVariantZxoumc(str, Enum):
    """The status of the alias."""

    CREATING = "CREATING"
    PREPARED = "PREPARED"
    FAILED = "FAILED"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    DISSOCIATED = "DISSOCIATED"

    __str__ = str.__str__


AgentAliasStatusVariantZxoumcOrStr: TypeAlias = Annotated[
    AgentAliasStatusVariantZxoumc | str, open_enum_validator(AgentAliasStatusVariantZxoumc)
]
