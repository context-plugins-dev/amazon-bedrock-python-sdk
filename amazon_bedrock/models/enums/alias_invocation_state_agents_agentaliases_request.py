from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AliasInvocationStateAgentsAgentaliasesRequest(str, Enum):
    """The invocation state for the agent alias. To pause the agent alias, set the value to REJECT_INVOCATIONS. To start
    the agent alias running again, set the value to ACCEPT_INVOCATIONS. Use the GetAgentAlias, or ListAgentAliases,
    operation to get the invocation state of an agent alias."""

    ACCEPT_INVOCATIONS = "ACCEPT_INVOCATIONS"
    REJECT_INVOCATIONS = "REJECT_INVOCATIONS"

    __str__ = str.__str__


AliasInvocationStateAgentsAgentaliasesRequestOrStr: TypeAlias = Annotated[
    AliasInvocationStateAgentsAgentaliasesRequest | str,
    open_enum_validator(AliasInvocationStateAgentsAgentaliasesRequest),
]
