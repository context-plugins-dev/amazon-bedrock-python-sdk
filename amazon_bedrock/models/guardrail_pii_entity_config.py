from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_guardrail_pii_entity_config import ActionGuardrailPiiEntityConfigOrStr
from .enums.input_action_guardrail_pii_entity_config import InputActionGuardrailPiiEntityConfigOrStr
from .enums.output_action_guardrail_pii_entity_config import OutputActionGuardrailPiiEntityConfigOrStr
from .enums.type_guardrail_pii_entity_config import TypeGuardrailPiiEntityConfigOrStr


class GuardrailPiiEntityConfig(SdkBaseModel):
    type_: TypeGuardrailPiiEntityConfigOrStr = Field(alias="type")
    """Configure guardrail type when the PII entity is detected. The following PIIs are used to block or mask sensitive
    information: General ADDRESS A physical address, such as "100 Main Street, Anytown, USA" or "Suite #12, Building
    123". An address can include information such as the street, building, location, city, state, country, county, zip
    code, precinct, and neighborhood. AGE An individual's age, including the quantity and unit of time. For example, in
    the phrase "I am 40 years old," Guardrails recognizes "40 years" as an age. NAME An individual's name. This entity
    type does not include titles"""

    action: ActionGuardrailPiiEntityConfigOrStr
    """Configure guardrail action when the PII entity is detected."""

    input_action: Optional[InputActionGuardrailPiiEntityConfigOrStr] = Field(default=UNSET, alias="inputAction")
    """Specifies the action to take when harmful content is detected in the input. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. ANONYMIZE – Mask the content and replace it with identifier
    tags. NONE – Take no action but return detection information in the trace response."""

    output_action: Optional[OutputActionGuardrailPiiEntityConfigOrStr] = Field(default=UNSET, alias="outputAction")
    """Specifies the action to take when harmful content is detected in the output. Supported values include: BLOCK –
    Block the content and replace it with blocked messaging. ANONYMIZE – Mask the content and replace it with identifier
    tags. NONE – Take no action but return detection information in the trace response."""

    input_enabled: Optional[bool] = Field(default=UNSET, alias="inputEnabled")
    """Specifies whether to enable guardrail evaluation on the input. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""

    output_enabled: Optional[bool] = Field(default=UNSET, alias="outputEnabled")
    """Specifies whether to enable guardrail evaluation on the output. When disabled, you aren't charged for the
    evaluation. The evaluation doesn't appear in the response."""


class GuardrailPiiEntityConfigDict(TypedDict):
    type_: TypeGuardrailPiiEntityConfigOrStr
    action: ActionGuardrailPiiEntityConfigOrStr
    input_action: NotRequired[InputActionGuardrailPiiEntityConfigOrStr]
    output_action: NotRequired[OutputActionGuardrailPiiEntityConfigOrStr]
    input_enabled: NotRequired[bool]
    output_enabled: NotRequired[bool]
