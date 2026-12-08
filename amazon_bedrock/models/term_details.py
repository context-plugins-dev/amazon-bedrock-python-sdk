from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .legal_term import LegalTerm, LegalTermDict
from .pricing_term import PricingTerm, PricingTermDict
from .support_term import SupportTerm, SupportTermDict
from .validity_term import ValidityTerm, ValidityTermDict


class TermDetails(SdkBaseModel):
    usage_based_pricing_term: PricingTerm = Field(alias="usageBasedPricingTerm")
    legal_term: LegalTerm = Field(alias="legalTerm")
    support_term: SupportTerm = Field(alias="supportTerm")
    validity_term: Optional[ValidityTerm] = Field(default=UNSET, alias="validityTerm")


class TermDetailsDict(TypedDict):
    usage_based_pricing_term: PricingTermDict
    legal_term: LegalTermDict
    support_term: SupportTermDict
    validity_term: NotRequired[ValidityTermDict]
