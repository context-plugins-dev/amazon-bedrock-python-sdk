from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cyclic_connection_flow_validation_details import (
    CyclicConnectionFlowValidationDetails,
    CyclicConnectionFlowValidationDetailsDict,
)
from .duplicate_condition_expression_flow_validation_details import (
    DuplicateConditionExpressionFlowValidationDetails,
    DuplicateConditionExpressionFlowValidationDetailsDict,
)
from .duplicate_connections_flow_validation_details import (
    DuplicateConnectionsFlowValidationDetails,
    DuplicateConnectionsFlowValidationDetailsDict,
)
from .incompatible_connection_data_type_flow_validation_details import (
    IncompatibleConnectionDataTypeFlowValidationDetails,
    IncompatibleConnectionDataTypeFlowValidationDetailsDict,
)
from .invalid_loop_boundary_flow_validation_details import (
    InvalidLoopBoundaryFlowValidationDetails,
    InvalidLoopBoundaryFlowValidationDetailsDict,
)
from .loop_incompatible_node_type_flow_validation_details import (
    LoopIncompatibleNodeTypeFlowValidationDetails,
    LoopIncompatibleNodeTypeFlowValidationDetailsDict,
)
from .malformed_condition_expression_flow_validation_details import (
    MalformedConditionExpressionFlowValidationDetails,
    MalformedConditionExpressionFlowValidationDetailsDict,
)
from .malformed_node_input_expression_flow_validation_details import (
    MalformedNodeInputExpressionFlowValidationDetails,
    MalformedNodeInputExpressionFlowValidationDetailsDict,
)
from .mismatched_node_input_type_flow_validation_details import (
    MismatchedNodeInputTypeFlowValidationDetails,
    MismatchedNodeInputTypeFlowValidationDetailsDict,
)
from .mismatched_node_output_type_flow_validation_details import (
    MismatchedNodeOutputTypeFlowValidationDetails,
    MismatchedNodeOutputTypeFlowValidationDetailsDict,
)
from .missing_connection_configuration_flow_validation_details import (
    MissingConnectionConfigurationFlowValidationDetails,
    MissingConnectionConfigurationFlowValidationDetailsDict,
)
from .missing_default_condition_flow_validation_details import (
    MissingDefaultConditionFlowValidationDetails,
    MissingDefaultConditionFlowValidationDetailsDict,
)
from .missing_loop_controller_node_flow_validation_details import (
    MissingLoopControllerNodeFlowValidationDetails,
    MissingLoopControllerNodeFlowValidationDetailsDict,
)
from .missing_loop_input_node_flow_validation_details import (
    MissingLoopInputNodeFlowValidationDetails,
    MissingLoopInputNodeFlowValidationDetailsDict,
)
from .missing_node_configuration_flow_validation_details import (
    MissingNodeConfigurationFlowValidationDetails,
    MissingNodeConfigurationFlowValidationDetailsDict,
)
from .missing_node_input_flow_validation_details import (
    MissingNodeInputFlowValidationDetails,
    MissingNodeInputFlowValidationDetailsDict,
)
from .missing_node_output_flow_validation_details import (
    MissingNodeOutputFlowValidationDetails,
    MissingNodeOutputFlowValidationDetailsDict,
)
from .multiple_loop_controller_nodes_flow_validation_details import (
    MultipleLoopControllerNodesFlowValidationDetails,
    MultipleLoopControllerNodesFlowValidationDetailsDict,
)
from .multiple_loop_input_nodes_flow_validation_details import (
    MultipleLoopInputNodesFlowValidationDetails,
    MultipleLoopInputNodesFlowValidationDetailsDict,
)
from .multiple_node_input_connections_flow_validation_details import (
    MultipleNodeInputConnectionsFlowValidationDetails,
    MultipleNodeInputConnectionsFlowValidationDetailsDict,
)
from .unfulfilled_node_input_flow_validation_details import (
    UnfulfilledNodeInputFlowValidationDetails,
    UnfulfilledNodeInputFlowValidationDetailsDict,
)
from .unknown_connection_condition_flow_validation_details import (
    UnknownConnectionConditionFlowValidationDetails,
    UnknownConnectionConditionFlowValidationDetailsDict,
)
from .unknown_connection_source_flow_validation_details import (
    UnknownConnectionSourceFlowValidationDetails,
    UnknownConnectionSourceFlowValidationDetailsDict,
)
from .unknown_connection_source_output_flow_validation_details import (
    UnknownConnectionSourceOutputFlowValidationDetails,
    UnknownConnectionSourceOutputFlowValidationDetailsDict,
)
from .unknown_connection_target_flow_validation_details import (
    UnknownConnectionTargetFlowValidationDetails,
    UnknownConnectionTargetFlowValidationDetailsDict,
)
from .unknown_connection_target_input_flow_validation_details import (
    UnknownConnectionTargetInputFlowValidationDetails,
    UnknownConnectionTargetInputFlowValidationDetailsDict,
)
from .unknown_node_input_flow_validation_details import (
    UnknownNodeInputFlowValidationDetails,
    UnknownNodeInputFlowValidationDetailsDict,
)
from .unknown_node_output_flow_validation_details import (
    UnknownNodeOutputFlowValidationDetails,
    UnknownNodeOutputFlowValidationDetailsDict,
)
from .unreachable_node_flow_validation_details import (
    UnreachableNodeFlowValidationDetails,
    UnreachableNodeFlowValidationDetailsDict,
)
from .unsatisfied_connection_conditions_flow_validation_details import (
    UnsatisfiedConnectionConditionsFlowValidationDetails,
    UnsatisfiedConnectionConditionsFlowValidationDetailsDict,
)


class FlowValidationDetails(SdkBaseModel):
    """Exactly one member is set."""

    cyclic_connection: Optional[CyclicConnectionFlowValidationDetails] = Field(default=UNSET, alias="cyclicConnection")
    duplicate_connections: Optional[DuplicateConnectionsFlowValidationDetails] = Field(
        default=UNSET, alias="duplicateConnections"
    )
    duplicate_condition_expression: Optional[DuplicateConditionExpressionFlowValidationDetails] = Field(
        default=UNSET, alias="duplicateConditionExpression"
    )
    unreachable_node: Optional[UnreachableNodeFlowValidationDetails] = Field(default=UNSET, alias="unreachableNode")
    unknown_connection_source: Optional[UnknownConnectionSourceFlowValidationDetails] = Field(
        default=UNSET, alias="unknownConnectionSource"
    )
    unknown_connection_source_output: Optional[UnknownConnectionSourceOutputFlowValidationDetails] = Field(
        default=UNSET, alias="unknownConnectionSourceOutput"
    )
    unknown_connection_target: Optional[UnknownConnectionTargetFlowValidationDetails] = Field(
        default=UNSET, alias="unknownConnectionTarget"
    )
    unknown_connection_target_input: Optional[UnknownConnectionTargetInputFlowValidationDetails] = Field(
        default=UNSET, alias="unknownConnectionTargetInput"
    )
    unknown_connection_condition: Optional[UnknownConnectionConditionFlowValidationDetails] = Field(
        default=UNSET, alias="unknownConnectionCondition"
    )
    malformed_condition_expression: Optional[MalformedConditionExpressionFlowValidationDetails] = Field(
        default=UNSET, alias="malformedConditionExpression"
    )
    malformed_node_input_expression: Optional[MalformedNodeInputExpressionFlowValidationDetails] = Field(
        default=UNSET, alias="malformedNodeInputExpression"
    )
    mismatched_node_input_type: Optional[MismatchedNodeInputTypeFlowValidationDetails] = Field(
        default=UNSET, alias="mismatchedNodeInputType"
    )
    mismatched_node_output_type: Optional[MismatchedNodeOutputTypeFlowValidationDetails] = Field(
        default=UNSET, alias="mismatchedNodeOutputType"
    )
    incompatible_connection_data_type: Optional[IncompatibleConnectionDataTypeFlowValidationDetails] = Field(
        default=UNSET, alias="incompatibleConnectionDataType"
    )
    missing_connection_configuration: Optional[MissingConnectionConfigurationFlowValidationDetails] = Field(
        default=UNSET, alias="missingConnectionConfiguration"
    )
    missing_default_condition: Optional[MissingDefaultConditionFlowValidationDetails] = Field(
        default=UNSET, alias="missingDefaultCondition"
    )
    missing_ending_nodes: Optional[dict[str, Any]] = Field(default=UNSET, alias="missingEndingNodes")
    missing_node_configuration: Optional[MissingNodeConfigurationFlowValidationDetails] = Field(
        default=UNSET, alias="missingNodeConfiguration"
    )
    missing_node_input: Optional[MissingNodeInputFlowValidationDetails] = Field(default=UNSET, alias="missingNodeInput")
    missing_node_output: Optional[MissingNodeOutputFlowValidationDetails] = Field(
        default=UNSET, alias="missingNodeOutput"
    )
    missing_starting_nodes: Optional[dict[str, Any]] = Field(default=UNSET, alias="missingStartingNodes")
    multiple_node_input_connections: Optional[MultipleNodeInputConnectionsFlowValidationDetails] = Field(
        default=UNSET, alias="multipleNodeInputConnections"
    )
    unfulfilled_node_input: Optional[UnfulfilledNodeInputFlowValidationDetails] = Field(
        default=UNSET, alias="unfulfilledNodeInput"
    )
    unsatisfied_connection_conditions: Optional[UnsatisfiedConnectionConditionsFlowValidationDetails] = Field(
        default=UNSET, alias="unsatisfiedConnectionConditions"
    )
    unspecified: Optional[dict[str, Any]] = UNSET
    unknown_node_input: Optional[UnknownNodeInputFlowValidationDetails] = Field(default=UNSET, alias="unknownNodeInput")
    unknown_node_output: Optional[UnknownNodeOutputFlowValidationDetails] = Field(
        default=UNSET, alias="unknownNodeOutput"
    )
    missing_loop_input_node: Optional[MissingLoopInputNodeFlowValidationDetails] = Field(
        default=UNSET, alias="missingLoopInputNode"
    )
    missing_loop_controller_node: Optional[MissingLoopControllerNodeFlowValidationDetails] = Field(
        default=UNSET, alias="missingLoopControllerNode"
    )
    multiple_loop_input_nodes: Optional[MultipleLoopInputNodesFlowValidationDetails] = Field(
        default=UNSET, alias="multipleLoopInputNodes"
    )
    multiple_loop_controller_nodes: Optional[MultipleLoopControllerNodesFlowValidationDetails] = Field(
        default=UNSET, alias="multipleLoopControllerNodes"
    )
    loop_incompatible_node_type: Optional[LoopIncompatibleNodeTypeFlowValidationDetails] = Field(
        default=UNSET, alias="loopIncompatibleNodeType"
    )
    invalid_loop_boundary: Optional[InvalidLoopBoundaryFlowValidationDetails] = Field(
        default=UNSET, alias="invalidLoopBoundary"
    )


class FlowValidationDetailsDict(TypedDict):
    cyclic_connection: NotRequired[CyclicConnectionFlowValidationDetailsDict]
    duplicate_connections: NotRequired[DuplicateConnectionsFlowValidationDetailsDict]
    duplicate_condition_expression: NotRequired[DuplicateConditionExpressionFlowValidationDetailsDict]
    unreachable_node: NotRequired[UnreachableNodeFlowValidationDetailsDict]
    unknown_connection_source: NotRequired[UnknownConnectionSourceFlowValidationDetailsDict]
    unknown_connection_source_output: NotRequired[UnknownConnectionSourceOutputFlowValidationDetailsDict]
    unknown_connection_target: NotRequired[UnknownConnectionTargetFlowValidationDetailsDict]
    unknown_connection_target_input: NotRequired[UnknownConnectionTargetInputFlowValidationDetailsDict]
    unknown_connection_condition: NotRequired[UnknownConnectionConditionFlowValidationDetailsDict]
    malformed_condition_expression: NotRequired[MalformedConditionExpressionFlowValidationDetailsDict]
    malformed_node_input_expression: NotRequired[MalformedNodeInputExpressionFlowValidationDetailsDict]
    mismatched_node_input_type: NotRequired[MismatchedNodeInputTypeFlowValidationDetailsDict]
    mismatched_node_output_type: NotRequired[MismatchedNodeOutputTypeFlowValidationDetailsDict]
    incompatible_connection_data_type: NotRequired[IncompatibleConnectionDataTypeFlowValidationDetailsDict]
    missing_connection_configuration: NotRequired[MissingConnectionConfigurationFlowValidationDetailsDict]
    missing_default_condition: NotRequired[MissingDefaultConditionFlowValidationDetailsDict]
    missing_ending_nodes: NotRequired[dict[str, Any]]
    missing_node_configuration: NotRequired[MissingNodeConfigurationFlowValidationDetailsDict]
    missing_node_input: NotRequired[MissingNodeInputFlowValidationDetailsDict]
    missing_node_output: NotRequired[MissingNodeOutputFlowValidationDetailsDict]
    missing_starting_nodes: NotRequired[dict[str, Any]]
    multiple_node_input_connections: NotRequired[MultipleNodeInputConnectionsFlowValidationDetailsDict]
    unfulfilled_node_input: NotRequired[UnfulfilledNodeInputFlowValidationDetailsDict]
    unsatisfied_connection_conditions: NotRequired[UnsatisfiedConnectionConditionsFlowValidationDetailsDict]
    unspecified: NotRequired[dict[str, Any]]
    unknown_node_input: NotRequired[UnknownNodeInputFlowValidationDetailsDict]
    unknown_node_output: NotRequired[UnknownNodeOutputFlowValidationDetailsDict]
    missing_loop_input_node: NotRequired[MissingLoopInputNodeFlowValidationDetailsDict]
    missing_loop_controller_node: NotRequired[MissingLoopControllerNodeFlowValidationDetailsDict]
    multiple_loop_input_nodes: NotRequired[MultipleLoopInputNodesFlowValidationDetailsDict]
    multiple_loop_controller_nodes: NotRequired[MultipleLoopControllerNodesFlowValidationDetailsDict]
    loop_incompatible_node_type: NotRequired[LoopIncompatibleNodeTypeFlowValidationDetailsDict]
    invalid_loop_boundary: NotRequired[InvalidLoopBoundaryFlowValidationDetailsDict]
