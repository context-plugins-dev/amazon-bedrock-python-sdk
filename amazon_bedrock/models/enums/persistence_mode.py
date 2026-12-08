from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersistenceMode(str, Enum):
    """Specifies whether the agent-generated answer is written back to the given short-term memory session, and applies
    only when sessionBinding is set. Valid values: DEFAULT (default) – Specifies that the question and the
    agent-generated answer are persisted to the session as a single event. This value requires generateResponse to be
    true. NONE – Specifies that the session is left unchanged."""

    DEFAULT = "DEFAULT"
    NONE = "NONE"

    __str__ = str.__str__


PersistenceModeOrStr: TypeAlias = Annotated[PersistenceMode | str, open_enum_validator(PersistenceMode)]
