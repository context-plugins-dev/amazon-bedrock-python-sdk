from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantGnprsa(str, Enum):
    """The status of the flow. The following statuses are possible: NotPrepared – The flow has been created or updated,
    but hasn't been prepared. If you just created the flow, you can't test it. If you updated the flow, the DRAFT
    version won't contain the latest changes for testing. Send a PrepareFlow request to package the latest changes into
    the DRAFT version. Preparing – The flow is being prepared so that the DRAFT version contains the latest changes for
    testing. Prepared – The flow is prepared and the DRAFT version contains the latest changes for testing. Failed – The
    last API operation that you"""

    FAILED = "Failed"
    PREPARED = "Prepared"
    PREPARING = "Preparing"
    NOT_PREPARED = "NotPrepared"

    __str__ = str.__str__


StatusVariantGnprsaOrStr: TypeAlias = Annotated[StatusVariantGnprsa | str, open_enum_validator(StatusVariantGnprsa)]
