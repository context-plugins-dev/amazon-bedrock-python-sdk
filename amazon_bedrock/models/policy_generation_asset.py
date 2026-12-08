from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding import Finding, FindingDict
from .policy_definition import PolicyDefinition, PolicyDefinitionDict


class PolicyGenerationAsset(SdkBaseModel):
    policy_generation_asset_id: str = Field(alias="policyGenerationAssetId")
    """The unique identifier for this generated policy asset within the policy generation request. This ID can be used
    to reference specific generated policy options when creating actual policies from the generation results."""

    definition: Optional[PolicyDefinition] = UNSET
    """Exactly one member is set."""

    raw_text_fragment: str = Field(alias="rawTextFragment")
    """The portion of the original natural language input that this generated policy asset addresses. This helps users
    understand which part of their policy description was translated into this specific Dogwood policy statement,
    enabling better policy selection and refinement. When a single natural language input describes multiple
    authorization requirements, the generation process creates separate policy assets for each requirement, with each
    asset's rawTextFragment showing which requirement it addresses. Use this mapping to verify that all parts of your
    natural language input were correctly transla"""

    findings: list[Finding]
    """Analysis findings and insights related to this specific generated policy asset. These findings may include
    validation results, potential issues, or recommendations for improvement to help users evaluate the quality and
    appropriateness of the generated policy."""


class PolicyGenerationAssetDict(TypedDict):
    policy_generation_asset_id: str
    definition: NotRequired[PolicyDefinitionDict]
    raw_text_fragment: str
    findings: list[FindingDict]
