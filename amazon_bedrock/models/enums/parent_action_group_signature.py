from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParentActionGroupSignature(str, Enum):
    """Specify a built-in or computer use action for this action group. If you specify a value, you must leave the
    description, apiSchema, and actionGroupExecutor fields empty for this action group. To allow your agent to request
    the user for additional information when trying to complete a task, set this field to AMAZON.UserInput. To allow
    your agent to generate, run, and troubleshoot code when trying to complete a task, set this field to
    AMAZON.CodeInterpreter. To allow your agent to use an Anthropic computer use tool, specify one of the following
    values. Computer use is a new Anthropic Claude mode"""

    AMAZON_USER_INPUT = "AMAZON.UserInput"
    AMAZON_CODE_INTERPRETER = "AMAZON.CodeInterpreter"
    ANTHROPIC_COMPUTER = "ANTHROPIC.Computer"
    ANTHROPIC_BASH = "ANTHROPIC.Bash"
    ANTHROPIC_TEXT_EDITOR = "ANTHROPIC.TextEditor"

    __str__ = str.__str__


ParentActionGroupSignatureOrStr: TypeAlias = Annotated[
    ParentActionGroupSignature | str, open_enum_validator(ParentActionGroupSignature)
]
