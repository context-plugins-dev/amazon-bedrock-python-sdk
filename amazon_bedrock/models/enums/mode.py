from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """The enforcement mode for the policy engine. Valid values include: LOG_ONLY - The policy engine evaluates each
    action against your policies and adds traces on whether tool calls would be allowed or denied, but does not enforce
    the decision. Use this mode to test and validate policies before enabling enforcement. ENFORCE - The policy engine
    evaluates actions against your policies and enforces decisions by allowing or denying agent operations. Test and
    validate policies in LOG_ONLY mode before enabling enforcement to avoid unintended denials or adversely affecting
    production traffic."""

    LOG_ONLY = "LOG_ONLY"
    ENFORCE = "ENFORCE"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
