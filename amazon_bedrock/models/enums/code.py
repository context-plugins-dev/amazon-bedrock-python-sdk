from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """Stable, machine-readable classification by fault attribution. Valid values: CONTENT_REJECTED – The review
    rejected the named field's content; revise the text and resubmit. CLIENT_ERROR – The review could not run for a
    customer-side reason, for example the customer managed AWS KMS key could not be used; fix the configuration and
    resubmit. INTERNAL_ERROR – The review could not complete due to a service fault; retry the create or update. New
    values may be added over time; your client should tolerate values it does not recognize and treat them as a
    failure."""

    CONTENT_REJECTED = "CONTENT_REJECTED"
    CLIENT_ERROR = "CLIENT_ERROR"
    INTERNAL_ERROR = "INTERNAL_ERROR"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
