from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AliasInvocationState(str, Enum):
    """The invocation state for the agent alias. If the agent alias is running, the value is ACCEPT_INVOCATIONS. If the
    agent alias is paused, the value is REJECT_INVOCATIONS. Use the UpdateAgentAlias operation to change the invocation
    state."""

    ACCEPT_INVOCATIONS = "ACCEPT_INVOCATIONS"
    REJECT_INVOCATIONS = "REJECT_INVOCATIONS"

    __str__ = str.__str__


AliasInvocationStateOrStr: TypeAlias = Annotated[AliasInvocationState | str, open_enum_validator(AliasInvocationState)]
