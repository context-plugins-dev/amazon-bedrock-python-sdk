from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PromptState(str, Enum):
    """Specifies whether to allow the agent to carry out the step specified in the promptType. If you set this value to
    DISABLED, the agent skips that step. The default state for each promptType is as follows. PRE_PROCESSING – DISABLED
    ORCHESTRATION – ENABLED KNOWLEDGE_BASE_RESPONSE_GENERATION – ENABLED POST_PROCESSING – DISABLED"""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


PromptStateOrStr: TypeAlias = Annotated[PromptState | str, open_enum_validator(PromptState)]
