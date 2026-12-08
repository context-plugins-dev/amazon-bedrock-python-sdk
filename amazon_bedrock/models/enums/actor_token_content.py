from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActorTokenContent(str, Enum):
    """The content type for the actor token in the token exchange."""

    NONE = "NONE"
    M2_M = "M2M"
    AWS_IAM_ID_TOKEN_JWT = "AWS_IAM_ID_TOKEN_JWT"

    __str__ = str.__str__


ActorTokenContentOrStr: TypeAlias = Annotated[ActorTokenContent | str, open_enum_validator(ActorTokenContent)]
