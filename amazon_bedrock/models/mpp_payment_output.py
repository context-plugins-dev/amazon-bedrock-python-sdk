from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MppPaymentOutput(SdkBaseModel):
    version: str
    """The MPP protocol version, for example "1" or "2"."""

    selected_payment_id: str = Field(alias="selectedPaymentId")
    """The id of the challenge that was paid, echoed from the input challenge so you can correlate the result without
    decoding the credential."""

    payment_credential: str = Field(alias="paymentCredential")
    """Ready-to-send value for the Authorization header, in the form "Payment &lt;base64url-token&gt;". Attach this
    header and retry the original request. To inspect the full credential, base64url-decode the token."""


class MppPaymentOutputDict(TypedDict):
    version: str
    selected_payment_id: str
    payment_credential: str
