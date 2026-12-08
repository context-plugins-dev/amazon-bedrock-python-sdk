from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGroupState(str, Enum):
    """Specifies whether the action group is available for the agent to invoke or not when sending an InvokeAgent
    request."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ActionGroupStateOrStr: TypeAlias = Annotated[ActionGroupState | str, open_enum_validator(ActionGroupState)]
