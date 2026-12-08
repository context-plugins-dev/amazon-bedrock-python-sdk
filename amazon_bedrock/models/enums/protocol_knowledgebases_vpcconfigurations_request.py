from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolKnowledgebasesVpcconfigurationsRequest(str, Enum):
    """The protocol used to connect to the resource. Specify HTTP for plaintext or HTTPS for TLS. When you specify
    HTTPS, you must also provide tlsServerName."""

    HTTP = "HTTP"
    HTTPS = "HTTPS"

    __str__ = str.__str__


ProtocolKnowledgebasesVpcconfigurationsRequestOrStr: TypeAlias = Annotated[
    ProtocolKnowledgebasesVpcconfigurationsRequest | str,
    open_enum_validator(ProtocolKnowledgebasesVpcconfigurationsRequest),
]
