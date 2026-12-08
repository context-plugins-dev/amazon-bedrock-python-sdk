from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyType(str, Enum):
    """The type of KMS key (CustomerManagedKey or ServiceManagedKey)."""

    CUSTOMER_MANAGED_KEY = "CustomerManagedKey"
    SERVICE_MANAGED_KEY = "ServiceManagedKey"

    __str__ = str.__str__


KeyTypeOrStr: TypeAlias = Annotated[KeyType | str, open_enum_validator(KeyType)]
