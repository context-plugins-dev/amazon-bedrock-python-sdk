from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeObservation(str, Enum):
    """Specifies what kind of information the agent returns in the observation. The following values are possible.
    ACTION_GROUP – The agent returns the result of an action group. KNOWLEDGE_BASE – The agent returns information from
    a knowledge base. FINISH – The agent returns a final response to the user with no follow-up. ASK_USER – The agent
    asks the user a question. REPROMPT – The agent prompts the user again for the same information."""

    ACTION_GROUP = "ACTION_GROUP"
    AGENT_COLLABORATOR = "AGENT_COLLABORATOR"
    KNOWLEDGE_BASE = "KNOWLEDGE_BASE"
    FINISH = "FINISH"
    ASK_USER = "ASK_USER"
    REPROMPT = "REPROMPT"

    __str__ = str.__str__


TypeObservationOrStr: TypeAlias = Annotated[TypeObservation | str, open_enum_validator(TypeObservation)]
