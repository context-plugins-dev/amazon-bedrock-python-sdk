from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteGatewayRuleResponse(str, Enum):
    """The status of the rule deletion operation."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusDeleteGatewayRuleResponseOrStr: TypeAlias = Annotated[
    StatusDeleteGatewayRuleResponse | str, open_enum_validator(StatusDeleteGatewayRuleResponse)
]
