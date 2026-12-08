from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.agentic_retrieve_stream_error import AgenticRetrieveStreamErrorBody, agentic_retrieve_stream_error_mapper
from ..errors.apply_guardrail_error import ApplyGuardrailErrorBody, apply_guardrail_error_mapper
from ..errors.cancel_automated_reasoning_policy_build_workflow_error import (
    CancelAutomatedReasoningPolicyBuildWorkflowErrorBody,
    cancel_automated_reasoning_policy_build_workflow_error_mapper,
)
from ..errors.check_ingested_document_acl_error import (
    CheckIngestedDocumentAclErrorBody,
    check_ingested_document_acl_error_mapper,
)
from ..errors.copy_blueprint_stage_error import CopyBlueprintStageErrorBody, copy_blueprint_stage_error_mapper
from ..errors.count_tokens_error import CountTokensErrorBody, count_tokens_error_mapper
from ..errors.create_automated_reasoning_policy_version_error import (
    CreateAutomatedReasoningPolicyVersionErrorBody,
    create_automated_reasoning_policy_version_error_mapper,
)
from ..errors.create_foundation_model_agreement_error import (
    CreateFoundationModelAgreementErrorBody,
    create_foundation_model_agreement_error_mapper,
)
from ..errors.create_model_invocation_job_error import (
    CreateModelInvocationJobErrorBody,
    create_model_invocation_job_error_mapper,
)
from ..errors.delete_foundation_model_agreement_error import (
    DeleteFoundationModelAgreementErrorBody,
    delete_foundation_model_agreement_error_mapper,
)
from ..errors.delete_memory_error import DeleteMemoryErrorBody, delete_memory_error_mapper
from ..errors.deregister_marketplace_model_endpoint_error import (
    DeregisterMarketplaceModelEndpointErrorBody,
    deregister_marketplace_model_endpoint_error_mapper,
)
from ..errors.export_automated_reasoning_policy_version_error import (
    ExportAutomatedReasoningPolicyVersionErrorBody,
    export_automated_reasoning_policy_version_error_mapper,
)
from ..errors.generate_query_error import GenerateQueryErrorBody, generate_query_error_mapper
from ..errors.get_account_data_retention_error import (
    GetAccountDataRetentionErrorBody,
    get_account_data_retention_error_mapper,
)
from ..errors.get_automated_reasoning_policy_annotations_error import (
    GetAutomatedReasoningPolicyAnnotationsErrorBody,
    get_automated_reasoning_policy_annotations_error_mapper,
)
from ..errors.get_automated_reasoning_policy_build_workflow_result_assets_error import (
    GetAutomatedReasoningPolicyBuildWorkflowResultAssetsErrorBody,
    get_automated_reasoning_policy_build_workflow_result_assets_error_mapper,
)
from ..errors.get_automated_reasoning_policy_next_scenario_error import (
    GetAutomatedReasoningPolicyNextScenarioErrorBody,
    get_automated_reasoning_policy_next_scenario_error_mapper,
)
from ..errors.get_automated_reasoning_policy_test_result_error import (
    GetAutomatedReasoningPolicyTestResultErrorBody,
    get_automated_reasoning_policy_test_result_error_mapper,
)
from ..errors.get_blueprint_optimization_status_error import (
    GetBlueprintOptimizationStatusErrorBody,
    get_blueprint_optimization_status_error_mapper,
)
from ..errors.get_data_automation_library_entity_error import (
    GetDataAutomationLibraryEntityErrorBody,
    get_data_automation_library_entity_error_mapper,
)
from ..errors.get_data_automation_status_error import (
    GetDataAutomationStatusErrorBody,
    get_data_automation_status_error_mapper,
)
from ..errors.get_document_content_error import GetDocumentContentErrorBody, get_document_content_error_mapper
from ..errors.get_execution_flow_snapshot_error import (
    GetExecutionFlowSnapshotErrorBody,
    get_execution_flow_snapshot_error_mapper,
)
from ..errors.get_foundation_model_availability_error import (
    GetFoundationModelAvailabilityErrorBody,
    get_foundation_model_availability_error_mapper,
)
from ..errors.get_ingested_document_acl_error import (
    GetIngestedDocumentAclErrorBody,
    get_ingested_document_acl_error_mapper,
)
from ..errors.get_memory_error import GetMemoryErrorBody, get_memory_error_mapper
from ..errors.get_memory_record2_error import GetMemoryRecord2ErrorBody, get_memory_record2_error_mapper
from ..errors.get_model_invocation_job_error import (
    GetModelInvocationJobErrorBody,
    get_model_invocation_job_error_mapper,
)
from ..errors.get_policy_engine_summary_error import (
    GetPolicyEngineSummaryErrorBody,
    get_policy_engine_summary_error_mapper,
)
from ..errors.get_policy_generation_summary_error import (
    GetPolicyGenerationSummaryErrorBody,
    get_policy_generation_summary_error_mapper,
)
from ..errors.get_policy_summary_error import GetPolicySummaryErrorBody, get_policy_summary_error_mapper
from ..errors.get_use_case_for_model_access_error import (
    GetUseCaseForModelAccessErrorBody,
    get_use_case_for_model_access_error_mapper,
)
from ..errors.ingest_data_error import IngestDataErrorBody, ingest_data_error_mapper
from ..errors.invoke_agent_error import InvokeAgentErrorBody, invoke_agent_error_mapper
from ..errors.invoke_agent_runtime_command_error import (
    InvokeAgentRuntimeCommandErrorBody,
    invoke_agent_runtime_command_error_mapper,
)
from ..errors.invoke_blueprint_optimization_async_error import (
    InvokeBlueprintOptimizationAsyncErrorBody,
    invoke_blueprint_optimization_async_error_mapper,
)
from ..errors.invoke_code_interpreter_error import InvokeCodeInterpreterErrorBody, invoke_code_interpreter_error_mapper
from ..errors.invoke_data_automation_async_error import (
    InvokeDataAutomationAsyncErrorBody,
    invoke_data_automation_async_error_mapper,
)
from ..errors.invoke_data_automation_error import InvokeDataAutomationErrorBody, invoke_data_automation_error_mapper
from ..errors.invoke_guardrail_checks_error import InvokeGuardrailChecksErrorBody, invoke_guardrail_checks_error_mapper
from ..errors.invoke_model_with_bidirectional_stream_error import (
    InvokeModelWithBidirectionalStreamErrorBody,
    invoke_model_with_bidirectional_stream_error_mapper,
)
from ..errors.invoke_web_search_error import InvokeWebSearchErrorBody, invoke_web_search_error_mapper
from ..errors.list_actors_error import ListActorsErrorBody, list_actors_error_mapper
from ..errors.list_agent_runtime_versions_by_capacity_provider_error import (
    ListAgentRuntimeVersionsByCapacityProviderErrorBody,
    list_agent_runtime_versions_by_capacity_provider_error_mapper,
)
from ..errors.list_automated_reasoning_policy_test_results_error import (
    ListAutomatedReasoningPolicyTestResultsErrorBody,
    list_automated_reasoning_policy_test_results_error_mapper,
)
from ..errors.list_data_automation_library_entities_error import (
    ListDataAutomationLibraryEntitiesErrorBody,
    list_data_automation_library_entities_error_mapper,
)
from ..errors.list_foundation_model_agreement_offers_error import (
    ListFoundationModelAgreementOffersErrorBody,
    list_foundation_model_agreement_offers_error_mapper,
)
from ..errors.list_memory_extraction_jobs_error import (
    ListMemoryExtractionJobsErrorBody,
    list_memory_extraction_jobs_error_mapper,
)
from ..errors.list_model_invocation_jobs_error import (
    ListModelInvocationJobsErrorBody,
    list_model_invocation_jobs_error_mapper,
)
from ..errors.list_payment_connectors_error import ListPaymentConnectorsErrorBody, list_payment_connectors_error_mapper
from ..errors.list_policy_engine_summaries_error import (
    ListPolicyEngineSummariesErrorBody,
    list_policy_engine_summaries_error_mapper,
)
from ..errors.list_policy_generation_assets_error import (
    ListPolicyGenerationAssetsErrorBody,
    list_policy_generation_assets_error_mapper,
)
from ..errors.list_policy_generation_summaries_error import (
    ListPolicyGenerationSummariesErrorBody,
    list_policy_generation_summaries_error_mapper,
)
from ..errors.list_policy_summaries_error import ListPolicySummariesErrorBody, list_policy_summaries_error_mapper
from ..errors.list_tags_for_resource_amazon_bedrock_operations_api_error import (
    ListTagsForResourceAmazonBedrockOperationsApiErrorBody,
    list_tags_for_resource_amazon_bedrock_operations_api_error_mapper,
)
from ..errors.list_tags_for_resource_amazon_bedrock_operations_api_post_error import (
    ListTagsForResourceAmazonBedrockOperationsApiPostErrorBody,
    list_tags_for_resource_amazon_bedrock_operations_api_post_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.optimize_prompt_error import OptimizePromptErrorBody, optimize_prompt_error_mapper
from ..errors.put_account_data_retention_error import (
    PutAccountDataRetentionErrorBody,
    put_account_data_retention_error_mapper,
)
from ..errors.put_use_case_for_model_access_error import (
    PutUseCaseForModelAccessErrorBody,
    put_use_case_for_model_access_error_mapper,
)
from ..errors.register_marketplace_model_endpoint_error import (
    RegisterMarketplaceModelEndpointErrorBody,
    register_marketplace_model_endpoint_error_mapper,
)
from ..errors.rerank_error import RerankErrorBody, rerank_error_mapper
from ..errors.retrieve_and_generate_error import RetrieveAndGenerateErrorBody, retrieve_and_generate_error_mapper
from ..errors.retrieve_and_generate_stream_error import (
    RetrieveAndGenerateStreamErrorBody,
    retrieve_and_generate_stream_error_mapper,
)
from ..errors.retrieve_error import RetrieveErrorBody, retrieve_error_mapper
from ..errors.retrieve_memory_records_error import RetrieveMemoryRecordsErrorBody, retrieve_memory_records_error_mapper
from ..errors.rotate_payment_connector_credentials_error import (
    RotatePaymentConnectorCredentialsErrorBody,
    rotate_payment_connector_credentials_error_mapper,
)
from ..errors.save_browser_session_profile_error import (
    SaveBrowserSessionProfileErrorBody,
    save_browser_session_profile_error_mapper,
)
from ..errors.search_registry_records_error import SearchRegistryRecordsErrorBody, search_registry_records_error_mapper
from ..errors.start_automated_reasoning_policy_build_workflow_error import (
    StartAutomatedReasoningPolicyBuildWorkflowErrorBody,
    start_automated_reasoning_policy_build_workflow_error_mapper,
)
from ..errors.start_automated_reasoning_policy_test_workflow_error import (
    StartAutomatedReasoningPolicyTestWorkflowErrorBody,
    start_automated_reasoning_policy_test_workflow_error_mapper,
)
from ..errors.start_memory_extraction_job_error import (
    StartMemoryExtractionJobErrorBody,
    start_memory_extraction_job_error_mapper,
)
from ..errors.stop_runtime_session_error import StopRuntimeSessionErrorBody, stop_runtime_session_error_mapper
from ..errors.submit_registry_record_for_approval_error import (
    SubmitRegistryRecordForApprovalErrorBody,
    submit_registry_record_for_approval_error_mapper,
)
from ..errors.synchronize_gateway_targets_error import (
    SynchronizeGatewayTargetsErrorBody,
    synchronize_gateway_targets_error_mapper,
)
from ..errors.tag_resource_amazon_bedrock_operations_api_error import (
    TagResourceAmazonBedrockOperationsApiErrorBody,
    tag_resource_amazon_bedrock_operations_api_error_mapper,
)
from ..errors.tag_resource_amazon_bedrock_operations_api_variant_dygmkn_error import (
    TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody,
    tag_resource_amazon_bedrock_operations_api_variant_dygmkn_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_amazon_bedrock_operations_api_error import (
    UntagResourceAmazonBedrockOperationsApiErrorBody,
    untag_resource_amazon_bedrock_operations_api_error_mapper,
)
from ..errors.untag_resource_amazon_bedrock_operations_api_post_error import (
    UntagResourceAmazonBedrockOperationsApiPostErrorBody,
    untag_resource_amazon_bedrock_operations_api_post_error_mapper,
)
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_automated_reasoning_policy_annotations_error import (
    UpdateAutomatedReasoningPolicyAnnotationsErrorBody,
    update_automated_reasoning_policy_annotations_error_mapper,
)
from ..errors.update_memory_error import UpdateMemoryErrorBody, update_memory_error_mapper
from ..errors.update_registry_record_status_error import (
    UpdateRegistryRecordStatusErrorBody,
    update_registry_record_status_error_mapper,
)
from ..models.agentic_retrieve_stream_request import AgenticRetrieveStreamRequest, AgenticRetrieveStreamRequestDict
from ..models.agentic_retrieve_stream_response import AgenticRetrieveStreamResponse
from ..models.agents_agent_aliases_sessions_session_id_text_request import (
    AgentsAgentAliasesSessionsSessionIdTextRequest,
    AgentsAgentAliasesSessionsSessionIdTextRequestDict,
)
from ..models.apply_guardrail_response import ApplyGuardrailResponse
from ..models.automated_reasoning_policies_build_workflows_annotations_request import (
    AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest,
    AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict,
)
from ..models.automated_reasoning_policies_build_workflows_test_workflows_request import (
    AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest,
    AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict,
)
from ..models.automated_reasoning_policies_versions_request import (
    AutomatedReasoningPoliciesVersionsRequest,
    AutomatedReasoningPoliciesVersionsRequestDict,
)
from ..models.automated_reasoning_policy_build_workflow_source import (
    AutomatedReasoningPolicyBuildWorkflowSource,
    AutomatedReasoningPolicyBuildWorkflowSourceDict,
)
from ..models.bedrock_agent_list_tags_for_resource_response import BedrockAgentListTagsForResourceResponse
from ..models.blueprints_copy_stage_request import BlueprintsCopyStageRequest, BlueprintsCopyStageRequestDict
from ..models.browser_profiles_save_request import BrowserProfilesSaveRequest, BrowserProfilesSaveRequestDict
from ..models.check_ingested_document_acl_response import CheckIngestedDocumentAclResponse
from ..models.code_interpreters_tools_invoke_request import (
    CodeInterpretersToolsInvokeRequest,
    CodeInterpretersToolsInvokeRequestDict,
)
from ..models.count_tokens_response import CountTokensResponse
from ..models.create_automated_reasoning_policy_version_response import CreateAutomatedReasoningPolicyVersionResponse
from ..models.create_foundation_model_agreement_request import (
    CreateFoundationModelAgreementRequest,
    CreateFoundationModelAgreementRequestDict,
)
from ..models.create_foundation_model_agreement_response import CreateFoundationModelAgreementResponse
from ..models.create_model_invocation_job_response import CreateModelInvocationJobResponse
from ..models.data_automation_libraries_entity_type_entities_request import (
    DataAutomationLibrariesEntityTypeEntitiesRequest,
    DataAutomationLibrariesEntityTypeEntitiesRequestDict,
)
from ..models.data_retention_request import DataRetentionRequest, DataRetentionRequestDict
from ..models.delete_foundation_model_agreement_request import (
    DeleteFoundationModelAgreementRequest,
    DeleteFoundationModelAgreementRequestDict,
)
from ..models.delete_memory_output import DeleteMemoryOutput
from ..models.enums.asset_type_get_automated_reasoning_policy_build_workflow_result_assets import (
    AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr,
)
from ..models.enums.build_workflow_type_amazon_bedrock_operations_api import (
    BuildWorkflowTypeAmazonBedrockOperationsApiOrStr,
)
from ..models.enums.entity_type import EntityTypeOrStr
from ..models.enums.offer_type import OfferTypeOrStr
from ..models.enums.sort_by import SortByOrStr
from ..models.enums.sort_order import SortOrderOrStr
from ..models.enums.status_equals_amazon_bedrock_operations_api import StatusEqualsAmazonBedrockOperationsApiOrStr
from ..models.enums.view import ViewOrStr
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_get_data_automation_status import XAmzTargetGetDataAutomationStatusOrStr
from ..models.enums.x_amz_target_invoke_data_automation_async import XAmzTargetInvokeDataAutomationAsyncOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.export_automated_reasoning_policy_version_response import ExportAutomatedReasoningPolicyVersionResponse
from ..models.gateways_synchronize_targets_request import (
    GatewaysSynchronizeTargetsRequest,
    GatewaysSynchronizeTargetsRequestDict,
)
from ..models.generate_query_request import GenerateQueryRequest, GenerateQueryRequestDict
from ..models.generate_query_response import GenerateQueryResponse
from ..models.get_account_data_retention_response import GetAccountDataRetentionResponse
from ..models.get_automated_reasoning_policy_annotations_response import GetAutomatedReasoningPolicyAnnotationsResponse
from ..models.get_automated_reasoning_policy_build_workflow_result_assets_response import (
    GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse,
)
from ..models.get_automated_reasoning_policy_next_scenario_response import (
    GetAutomatedReasoningPolicyNextScenarioResponse,
)
from ..models.get_automated_reasoning_policy_test_result_response import GetAutomatedReasoningPolicyTestResultResponse
from ..models.get_blueprint_optimization_status_response import GetBlueprintOptimizationStatusResponse
from ..models.get_data_automation_library_entity_response import GetDataAutomationLibraryEntityResponse
from ..models.get_document_content_response import GetDocumentContentResponse
from ..models.get_execution_flow_snapshot_response import GetExecutionFlowSnapshotResponse
from ..models.get_foundation_model_availability_response import GetFoundationModelAvailabilityResponse
from ..models.get_ingested_document_acl_response import GetIngestedDocumentAclResponse
from ..models.get_memory_output import GetMemoryOutput
from ..models.get_memory_record_output import GetMemoryRecordOutput
from ..models.get_model_invocation_job_response import GetModelInvocationJobResponse
from ..models.get_policy_engine_summary_response import GetPolicyEngineSummaryResponse
from ..models.get_policy_generation_summary_response import GetPolicyGenerationSummaryResponse
from ..models.get_policy_summary_response import GetPolicySummaryResponse
from ..models.get_use_case_for_model_access_response import GetUseCaseForModelAccessResponse
from ..models.guardrail_checks_invoke_request import GuardrailChecksInvokeRequest, GuardrailChecksInvokeRequestDict
from ..models.guardrail_version_apply_request import GuardrailVersionApplyRequest, GuardrailVersionApplyRequestDict
from ..models.ingest_data_output import IngestDataOutput
from ..models.invoke_agent_response import InvokeAgentResponse
from ..models.invoke_agent_runtime_command_request_body import (
    InvokeAgentRuntimeCommandRequestBody,
    InvokeAgentRuntimeCommandRequestBodyDict,
)
from ..models.invoke_agent_runtime_command_response import InvokeAgentRuntimeCommandResponse
from ..models.invoke_blueprint_optimization_async_request import (
    InvokeBlueprintOptimizationAsyncRequest,
    InvokeBlueprintOptimizationAsyncRequestDict,
)
from ..models.invoke_blueprint_optimization_async_response import InvokeBlueprintOptimizationAsyncResponse
from ..models.invoke_code_interpreter_response import InvokeCodeInterpreterResponse
from ..models.invoke_guardrail_checks_response import InvokeGuardrailChecksResponse
from ..models.invoke_model_with_bidirectional_stream_input import (
    InvokeModelWithBidirectionalStreamInput,
    InvokeModelWithBidirectionalStreamInputDict,
)
from ..models.invoke_model_with_bidirectional_stream_response import InvokeModelWithBidirectionalStreamResponse
from ..models.invoke_web_search_output import InvokeWebSearchOutput
from ..models.knowledgebases_datasources_check_ingested_document_acl_request import (
    KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest,
    KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict,
)
from ..models.knowledgebases_datasources_documents_document_id_content_request import (
    KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest,
    KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict,
)
from ..models.knowledgebases_datasources_get_ingested_document_acl_request import (
    KnowledgebasesDatasourcesGetIngestedDocumentAclRequest,
    KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict,
)
from ..models.knowledgebases_retrieve_request import KnowledgebasesRetrieveRequest, KnowledgebasesRetrieveRequestDict
from ..models.list_actors_output import ListActorsOutput
from ..models.list_agent_runtime_versions_by_capacity_provider_output import (
    ListAgentRuntimeVersionsByCapacityProviderOutput,
)
from ..models.list_automated_reasoning_policy_test_results_response import (
    ListAutomatedReasoningPolicyTestResultsResponse,
)
from ..models.list_data_automation_library_entities_response import ListDataAutomationLibraryEntitiesResponse
from ..models.list_foundation_model_agreement_offers_response import ListFoundationModelAgreementOffersResponse
from ..models.list_memory_extraction_jobs_output import ListMemoryExtractionJobsOutput
from ..models.list_model_invocation_jobs_response import ListModelInvocationJobsResponse
from ..models.list_payment_connectors_response import ListPaymentConnectorsResponse
from ..models.list_policy_engine_summaries_response import ListPolicyEngineSummariesResponse
from ..models.list_policy_generation_assets_response import ListPolicyGenerationAssetsResponse
from ..models.list_policy_generation_summaries_response import ListPolicyGenerationSummariesResponse
from ..models.list_policy_summaries_response import ListPolicySummariesResponse
from ..models.list_tags_for_resource_request_list_tags_for_resource import (
    ListTagsForResourceRequestListTagsForResource,
    ListTagsForResourceRequestListTagsForResourceDict,
)
from ..models.list_tags_for_resource_response import ListTagsForResourceResponse
from ..models.marketplace_model_endpoints_registration_request import (
    MarketplaceModelEndpointsRegistrationRequest,
    MarketplaceModelEndpointsRegistrationRequestDict,
)
from ..models.memories_actors_request import MemoriesActorsRequest, MemoriesActorsRequestDict
from ..models.memories_extraction_jobs_request import MemoriesExtractionJobsRequest, MemoriesExtractionJobsRequestDict
from ..models.memories_extraction_jobs_start_request import (
    MemoriesExtractionJobsStartRequest,
    MemoriesExtractionJobsStartRequestDict,
)
from ..models.memories_ingest_request import MemoriesIngestRequest, MemoriesIngestRequestDict
from ..models.memories_retrieve_request import MemoriesRetrieveRequest, MemoriesRetrieveRequestDict
from ..models.memories_update_request import MemoriesUpdateRequest, MemoriesUpdateRequestDict
from ..models.model_count_tokens_request import ModelCountTokensRequest, ModelCountTokensRequestDict
from ..models.model_invocation_job_request import ModelInvocationJobRequest, ModelInvocationJobRequestDict
from ..models.optimize_prompt_request import OptimizePromptRequest, OptimizePromptRequestDict
from ..models.optimize_prompt_response import OptimizePromptResponse
from ..models.payments_managers_connectors_rotate_credentials_request import (
    PaymentsManagersConnectorsRotateCredentialsRequest,
    PaymentsManagersConnectorsRotateCredentialsRequestDict,
)
from ..models.put_account_data_retention_response import PutAccountDataRetentionResponse
from ..models.register_marketplace_model_endpoint_response import RegisterMarketplaceModelEndpointResponse
from ..models.registries_records_status_request import (
    RegistriesRecordsStatusRequest,
    RegistriesRecordsStatusRequestDict,
)
from ..models.registry_records_search_request import RegistryRecordsSearchRequest, RegistryRecordsSearchRequestDict
from ..models.rerank_request import RerankRequest, RerankRequestDict
from ..models.rerank_response import RerankResponse
from ..models.retrieve_and_generate_request import RetrieveAndGenerateRequest, RetrieveAndGenerateRequestDict
from ..models.retrieve_and_generate_response import RetrieveAndGenerateResponse
from ..models.retrieve_and_generate_stream_request import (
    RetrieveAndGenerateStreamRequest,
    RetrieveAndGenerateStreamRequestDict,
)
from ..models.retrieve_and_generate_stream_response import RetrieveAndGenerateStreamResponse
from ..models.retrieve_memory_records_output import RetrieveMemoryRecordsOutput
from ..models.retrieve_response import RetrieveResponse
from ..models.rotate_payment_connector_credentials_response import RotatePaymentConnectorCredentialsResponse
from ..models.runtimes_stopruntimesession_request import (
    RuntimesStopruntimesessionRequest,
    RuntimesStopruntimesessionRequestDict,
)
from ..models.save_browser_session_profile_response import SaveBrowserSessionProfileResponse
from ..models.search_registry_records_response import SearchRegistryRecordsResponse
from ..models.start_automated_reasoning_policy_build_workflow_response import (
    StartAutomatedReasoningPolicyBuildWorkflowResponse,
)
from ..models.start_automated_reasoning_policy_test_workflow_response import (
    StartAutomatedReasoningPolicyTestWorkflowResponse,
)
from ..models.start_memory_extraction_job_output import StartMemoryExtractionJobOutput
from ..models.stop_runtime_session_response import StopRuntimeSessionResponse
from ..models.submit_registry_record_for_approval_response import SubmitRegistryRecordForApprovalResponse
from ..models.synchronize_gateway_targets_response import SynchronizeGatewayTargetsResponse
from ..models.tag_resource_request_tag_resource import TagResourceRequestTagResource, TagResourceRequestTagResourceDict
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.untag_resource_request_untag_resource import (
    UntagResourceRequestUntagResource,
    UntagResourceRequestUntagResourceDict,
)
from ..models.update_automated_reasoning_policy_annotations_response import (
    UpdateAutomatedReasoningPolicyAnnotationsResponse,
)
from ..models.update_memory_output import UpdateMemoryOutput
from ..models.update_registry_record_status_response import UpdateRegistryRecordStatusResponse
from ..models.use_case_for_model_access_request import UseCaseForModelAccessRequest, UseCaseForModelAccessRequestDict
from ..models.web_search_invoke_request import WebSearchInvokeRequest, WebSearchInvokeRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def agentic_retrieve_stream(
        self,
        *,
        body: AgenticRetrieveStreamRequest | AgenticRetrieveStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AgenticRetrieveStreamResponse:
        """Retrieves information from one or more knowledge bases using an agentic approach. Agentic retrieval uses a
        foundation model to intelligently decompose complex queries into sub-queries and iteratively retrieve relevant
        information from your knowledge bases. This approach improves retrieval accuracy for complex, multi-step
        questions that a single retrieval pass might not fully address. The operation returns results through a stream
        that includes retrieval results, trace events for visibility into the process, and a generated response
        synthesized from the results by default, which can be turned off.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(self._with_raw_response.agentic_retrieve_stream(body=body, request_options=request_options))

    def apply_guardrail(
        self,
        guardrail_identifier: str,
        guardrail_version: str,
        *,
        body: GuardrailVersionApplyRequest | GuardrailVersionApplyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApplyGuardrailResponse:
        """The action to apply a guardrail. For troubleshooting some of the common errors you might encounter when using
        the ApplyGuardrail API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon Bedrock User Guide

        Args:
            guardrail_identifier: The guardrail identifier used in the request to apply the guardrail.
            guardrail_version: The guardrail version used in the request to apply the guardrail.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ServiceUnavailableException ThrottlingException
                ``error`` is ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.apply_guardrail(
                guardrail_identifier, guardrail_version, body=body, request_options=request_options
            ),
        )

    def cancel_automated_reasoning_policy_build_workflow(
        self, policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels a running Automated Reasoning policy build workflow. This stops the policy generation process and
        prevents further processing of the source documents.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to cancel.
            build_workflow_id: The unique identifier of the build workflow to cancel. You can get this ID from the
                StartAutomatedReasoningPolicyBuildWorkflow response or by listing build workflows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_automated_reasoning_policy_build_workflow(
                policy_arn, build_workflow_id, request_options=request_options
            ),
        )

    def check_ingested_document_acl(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest
            | KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CheckIngestedDocumentAclResponse:
        """Checks whether a user has access to a specific document by verifying against the ingested access control list
        (ACL) in a knowledge base. Use this operation to validate that document-level access control is working as
        expected after ingestion. To use this operation, you must have the bedrock:CheckIngestedDocumentAcl permission.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.check_ingested_document_acl(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    def copy_blueprint_stage(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsCopyStageRequest | BlueprintsCopyStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Copies a Blueprint from one stage to another

        Args:
            blueprint_arn: Blueprint to be copied
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.copy_blueprint_stage(blueprint_arn, body=body, request_options=request_options)
        )

    def count_tokens(
        self,
        model_id: str,
        *,
        body: ModelCountTokensRequest | ModelCountTokensRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CountTokensResponse:
        """Returns the token count for a given inference request. This operation helps you estimate token usage before
        sending requests to foundation models by returning the token count that would be used if the same input were
        sent to the model in an inference request. Token counting is model-specific because different models use
        different tokenization strategies. The token count returned by this operation will match the token count that
        would be charged if the same input were sent to the model in an InvokeModel or Converse request. You can use
        this operation to: Estimate costs before sending inference requests. Optimize prompts to fit within token
        limits. Plan for token usage in your applications. This operation accepts the same input formats as InvokeModel
        and Converse, allowing you to count tokens for both raw text inputs and structured conversation formats. The
        following operations are related to CountTokens: InvokeModel - Sends inference requests to foundation models
        Converse - Sends conversation-based inference requests to foundation models

        Args:
            model_id: The unique identifier or ARN of the foundation model to use for token counting. Each model
                processes tokens differently, so the token count is specific to the model you specify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.count_tokens(model_id, body=body, request_options=request_options))

    def create_automated_reasoning_policy_version(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateAutomatedReasoningPolicyVersionResponse:
        """Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy
        rules while maintaining previous versions for rollback or comparison purposes.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_automated_reasoning_policy_version(
                policy_arn, body=body, request_options=request_options
            ),
        )

    def create_foundation_model_agreement(
        self,
        *,
        body: CreateFoundationModelAgreementRequest | CreateFoundationModelAgreementRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFoundationModelAgreementResponse:
        """Request a model access agreement for the specified model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_foundation_model_agreement(body=body, request_options=request_options)
        )

    def create_model_invocation_job(
        self,
        *,
        body: ModelInvocationJobRequest | ModelInvocationJobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateModelInvocationJobResponse:
        """Creates a batch inference job to invoke a model on multiple prompts. Format your data according to Format
        your inference data and upload it to an Amazon S3 bucket. For more information, see Process multiple prompts
        with batch inference. The response returns a jobArn that you can use to stop or get details about the job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_model_invocation_job(body=body, request_options=request_options))

    def delete_foundation_model_agreement(
        self,
        *,
        body: DeleteFoundationModelAgreementRequest | DeleteFoundationModelAgreementRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete the model access agreement for the specified model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_foundation_model_agreement(body=body, request_options=request_options)
        )

    def delete_memory(
        self, memory_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteMemoryOutput:
        """Deletes an Amazon Bedrock AgentCore Memory resource. When you delete a memory resource, it is permanently
        removed.

        Args:
            memory_id: The unique identifier of the memory to delete.
            client_token: A client token is used for keeping track of idempotent requests. It can contain a session id
                which can be around 250 chars, combined with a unique Amazon Web Services identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException |
                BedrockAgentcoreControlThrottledException | BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_memory(memory_id, client_token=client_token, request_options=request_options)
        )

    def deregister_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deregisters an endpoint for a model from Amazon Bedrock Marketplace. This operation removes the endpoint's
        association with Amazon Bedrock but does not delete the underlying Amazon SageMaker endpoint.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to deregister.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.deregister_marketplace_model_endpoint(endpoint_arn, request_options=request_options)
        )

    def export_automated_reasoning_policy_version(
        self, policy_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ExportAutomatedReasoningPolicyVersionResponse:
        """Exports the policy definition for an Automated Reasoning policy version. Returns the complete policy
        definition including rules, variables, and custom variable types in a structured format.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to export. Can be either the
                unversioned ARN for the draft policy or a versioned ARN for a specific policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.export_automated_reasoning_policy_version(
                policy_arn, request_options=request_options
            ),
        )

    def generate_query(
        self,
        *,
        body: GenerateQueryRequest | GenerateQueryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GenerateQueryResponse:
        """Generates an SQL query from a natural language query. For more information, see Generate a query for
        structured data in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(self._with_raw_response.generate_query(body=body, request_options=request_options))

    def get_account_data_retention(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAccountDataRetentionResponse:
        """Returns the account-wide data retention mode for Amazon Bedrock.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_account_data_retention(request_options=request_options))

    def get_automated_reasoning_policy_annotations(
        self, policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyAnnotationsResponse:
        """Retrieves the current annotations for an Automated Reasoning policy build workflow. Annotations contain
        corrections to the rules, variables and types to be applied to the policy.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to
                retrieve.
            build_workflow_id: The unique identifier of the build workflow whose annotations you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_automated_reasoning_policy_annotations(
                policy_arn, build_workflow_id, request_options=request_options
            ),
        )

    def get_automated_reasoning_policy_build_workflow_result_assets(
        self,
        policy_arn: str,
        build_workflow_id: str,
        asset_type: AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr,
        *,
        asset_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse:
        """Retrieves the resulting assets from a completed Automated Reasoning policy build workflow, including build
        logs, quality reports, and generated policy artifacts.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow assets you
                want to retrieve.
            build_workflow_id: The unique identifier of the build workflow whose result assets you want to retrieve.
            asset_type: The type of asset to retrieve (e.g., BUILD_LOG, QUALITY_REPORT, POLICY_DEFINITION,
                GENERATED_TEST_CASES, POLICY_SCENARIOS, FIDELITY_REPORT, ASSET_MANIFEST, SOURCE_DOCUMENT).
            asset_id: The unique identifier of the specific asset to retrieve when multiple assets of the same type
                exist. This is required when retrieving SOURCE_DOCUMENT assets, as multiple source documents may have
                been used in the workflow. The asset ID can be obtained from the asset manifest.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_automated_reasoning_policy_build_workflow_result_assets(
                policy_arn, build_workflow_id, asset_type, asset_id=asset_id, request_options=request_options
            ),
        )

    def get_automated_reasoning_policy_next_scenario(
        self, policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyNextScenarioResponse:
        """Retrieves the next test scenario for validating an Automated Reasoning policy. This is used during the
        interactive policy refinement process to test policy behavior.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which you want to get the
                next test scenario.
            build_workflow_id: The unique identifier of the build workflow associated with the test scenarios.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_automated_reasoning_policy_next_scenario(
                policy_arn, build_workflow_id, request_options=request_options
            ),
        )

    def get_automated_reasoning_policy_test_result(
        self,
        policy_arn: str,
        build_workflow_id: str,
        test_case_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAutomatedReasoningPolicyTestResultResponse:
        """Retrieves the test result for a specific Automated Reasoning policy test. Returns detailed validation
        findings and execution status.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy.
            build_workflow_id: The build workflow identifier. The build workflow must display a COMPLETED status to get
                results.
            test_case_id: The unique identifier of the test for which to retrieve results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_automated_reasoning_policy_test_result(
                policy_arn, build_workflow_id, test_case_id, request_options=request_options
            ),
        )

    def get_blueprint_optimization_status(
        self, invocation_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBlueprintOptimizationStatusResponse:
        """API used to get blueprint optimization status.

        Args:
            invocation_arn: Invocation arn.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_blueprint_optimization_status(invocation_arn, request_options=request_options)
        )

    def get_data_automation_library_entity(
        self,
        library_arn: str,
        entity_type: EntityTypeOrStr,
        entity_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDataAutomationLibraryEntityResponse:
        """Gets an existing entity based on entity type from the library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            entity_type: The entity type for which the entity is requested
            entity_id: Unique identifier for the entity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_data_automation_library_entity(
                library_arn, entity_type, entity_id, request_options=request_options
            ),
        )

    def get_data_automation_status(
        self,
        x_amz_target: XAmzTargetGetDataAutomationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """API used to get data automation status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_data_automation_status(x_amz_target, request_options=request_options))

    def get_document_content(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        document_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest
            | KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDocumentContentResponse:
        """Retrieves the content of an ingested document from a knowledge base, or of an image embedded in the document.
        Returns a pre-signed URL for downloading the content. Use this operation to display the source of a Retrieve
        result.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            document_id: The unique identifier of the document to retrieve content for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_document_content(
                knowledge_base_id, data_source_id, document_id, body=body, request_options=request_options
            ),
        )

    def get_execution_flow_snapshot(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetExecutionFlowSnapshotResponse:
        """Retrieves the flow definition snapshot used for a flow execution. The snapshot represents the flow metadata
        and definition as it existed at the time the execution was started. Note that even if the flow is edited after
        an execution starts, the snapshot connected to the execution remains unchanged. Flow executions is in preview
        release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the flow execution.
            execution_identifier: The unique identifier of the flow execution.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_execution_flow_snapshot(
                flow_identifier, flow_alias_identifier, execution_identifier, request_options=request_options
            ),
        )

    def get_foundation_model_availability(
        self, model_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFoundationModelAvailabilityResponse:
        """Get information about the Foundation model availability.

        Args:
            model_id: The model Id of the foundation model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_foundation_model_availability(model_id, request_options=request_options)
        )

    def get_ingested_document_acl(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesGetIngestedDocumentAclRequest
            | KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIngestedDocumentAclResponse:
        """Retrieves the ingested access control list (ACL) for a specific document in a knowledge base. Use this
        operation to inspect the allow and deny lists that were ingested for a document to troubleshoot access control
        issues. To use this operation, you must have the bedrock:GetIngestedDocumentAcl permission.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_ingested_document_acl(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    def get_memory(
        self, memory_id: str, *, view: ViewOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetMemoryOutput:
        """Retrieve an existing Amazon Bedrock AgentCore Memory resource.

        Args:
            memory_id: The unique identifier of the memory to retrieve.
            view: The level of detail to return for the memory.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ThrottledException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | BedrockAgentcoreControlThrottledException |
                BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(self._with_raw_response.get_memory(memory_id, view=view, request_options=request_options))

    def get_memory_record2(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMemoryRecordOutput:
        """Retrieves a specific memory record from an AgentCore Memory resource. To use this operation, you must have
        the bedrock-agentcore:GetMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the memory record.
            memory_record_id: The identifier of the memory record to retrieve.
            namespace: The namespace of the memory record to retrieve. This value is used for IAM condition key
                authorization.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.get_memory_record2(
                memory_id, memory_record_id, namespace=namespace, request_options=request_options
            ),
        )

    def get_model_invocation_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetModelInvocationJobResponse:
        """Gets details about a batch inference job. For more information, see Monitor batch inference jobs

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the batch inference job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_model_invocation_job(job_identifier, request_options=request_options))

    def get_policy_engine_summary(
        self, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicyEngineSummaryResponse:
        """Retrieves a metadata-only summary of a specific policy engine without decrypting customer content. This
        lightweight read operation returns resource identifiers, status, timestamps, and the encryption key ARN, but
        does not include the description or status reasons. Because this operation does not require access to the
        customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only
        metadata is needed.

        Args:
            policy_engine_id: The unique identifier of the policy engine to retrieve the summary for. This must be a
                valid policy engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_policy_engine_summary(policy_engine_id, request_options=request_options)
        )

    def get_policy_generation_summary(
        self, policy_generation_id: str, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicyGenerationSummaryResponse:
        """Retrieves a metadata-only summary of a specific policy generation request without decrypting customer
        content. This lightweight read operation returns resource identifiers, status, timestamps, and findings, but
        does not include status reasons. Because this operation does not require access to the customer's KMS key, it is
        suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            policy_generation_id: The unique identifier of the policy generation request to retrieve the summary for.
            policy_engine_id: The identifier of the policy engine associated with the policy generation request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_policy_generation_summary(
                policy_generation_id, policy_engine_id, request_options=request_options
            ),
        )

    def get_policy_summary(
        self, policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetPolicySummaryResponse:
        """Retrieves a metadata-only summary of a specific policy without decrypting customer content. This lightweight
        read operation returns resource identifiers, status, and timestamps, but does not include the policy definition,
        description, or status reasons. Because this operation does not require access to the customer's KMS key, it is
        suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to retrieve the summary for.
            policy_id: The unique identifier of the policy to retrieve the summary for. This must be a valid policy ID
                that exists within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_policy_summary(policy_engine_id, policy_id, request_options=request_options)
        )

    def get_use_case_for_model_access(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetUseCaseForModelAccessResponse:
        """Get usecase for model access.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_use_case_for_model_access(request_options=request_options))

    def ingest_data(
        self,
        memory_id: str,
        *,
        body: MemoriesIngestRequest | MemoriesIngestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IngestDataOutput:
        """Submits content directly for ingestion to generate long-term memory records in a AgentCore Memory resource.
        To use this operation, you must have the bedrock-agentcore:IngestData permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource to ingest content into.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(self._with_raw_response.ingest_data(memory_id, body=body, request_options=request_options))

    def invoke_agent(
        self,
        agent_id: str,
        agent_alias_id: str,
        session_id: str,
        *,
        x_amz_source_arn: str | None = None,
        body: (
            AgentsAgentAliasesSessionsSessionIdTextRequest | AgentsAgentAliasesSessionsSessionIdTextRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeAgentResponse:
        """Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For
        capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can
        continue to use the service as normal. For more information, see Amazon Bedrock Agents Classic availability
        change. Sends a prompt for the agent to process and respond to. Note the following fields for the request: To
        continue the same conversation with an agent, use the same sessionId value in the request. To activate trace
        enablement, turn enableTrace to true. Trace enablement helps you follow the agent's reasoning process that led
        it to the information it processed, the actions it took, and the final result it yielded. For more information,
        see Trace enablement. End a conversation by setting endSession to true. In the sessionState object, you can
        include attributes for the session or prompt or, if you configured an action group to return control, results
        from invocation of the action group. The response contains both chunk and trace attributes. The final response
        is returned in the bytes field of the chunk object. The InvokeAgent returns one chunk for the entire
        interaction. The

        Args:
            agent_id: The unique identifier of the agent to use.
            agent_alias_id: The alias of the agent to use.
            session_id: The unique identifier of the session. Use the same value across requests to continue the same
                conversation.
            x_amz_source_arn: The ARN of the resource making the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException;
                ModelNotReadyException InternalServerException ResourceNotFoundException ServiceQuotaExceededException;
                ValidationException ThrottlingException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | DependencyFailedException |
                ThrottlingException | BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_agent(
                agent_id,
                agent_alias_id,
                session_id,
                x_amz_source_arn=x_amz_source_arn,
                body=body,
                request_options=request_options,
            ),
        )

    def invoke_agent_runtime_command(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        account_id: str | None = None,
        accept: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        body: InvokeAgentRuntimeCommandRequestBody | InvokeAgentRuntimeCommandRequestBodyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeAgentRuntimeCommandResponse:
        """Executes a command in a runtime session container and streams the output back to the caller. This operation
        allows you to run shell commands within the agent runtime environment and receive real-time streaming responses
        including standard output and standard error. To invoke a command, you must specify the agent runtime ARN and a
        runtime session ID. The command execution supports streaming responses, allowing you to receive output as it
        becomes available through contentStart, contentDelta, and contentStop events. To use this operation, you must
        have the bedrock-agentcore:InvokeAgentRuntimeCommand permission.

        Args:
            agent_runtime_arn: The Amazon Resource Name (ARN) of the agent runtime on which to execute the command. This
                identifies the specific agent runtime environment where the command will run.
            qualifier: The qualifier to use for the agent runtime. This is an endpoint name that points to a specific
                version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime.
            account_id: The identifier of the Amazon Web Services account for the agent runtime resource. This parameter
                is required when you specify an agent ID instead of the full ARN for agentRuntimeArn.
            accept: The desired MIME type for the response from the agent runtime command. This tells the agent runtime
                what format to use for the response data. Common values include application/json for JSON data.
            x_amzn_bedrock_agent_core_runtime_session_id: The unique identifier of the runtime session in which to
                execute the command. This session ID is used to maintain state and context across multiple command
                invocations.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            tracestate: The trace state information for distributed tracing.
            baggage: Additional context information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException RetryableConflictException
                RuntimeClientError ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RetryableConflictException | RuntimeClientError | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_agent_runtime_command(
                agent_runtime_arn,
                qualifier=qualifier,
                account_id=account_id,
                accept=accept,
                x_amzn_bedrock_agent_core_runtime_session_id=x_amzn_bedrock_agent_core_runtime_session_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                tracestate=tracestate,
                baggage=baggage,
                body=body,
                request_options=request_options,
            ),
        )

    def invoke_blueprint_optimization_async(
        self,
        *,
        body: InvokeBlueprintOptimizationAsyncRequest | InvokeBlueprintOptimizationAsyncRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeBlueprintOptimizationAsyncResponse:
        """Invoke an async job to perform Blueprint Optimization

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockDataAutomationValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_blueprint_optimization_async(body=body, request_options=request_options)
        )

    def invoke_code_interpreter(
        self,
        code_interpreter_identifier: str,
        *,
        x_amzn_code_interpreter_session_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersToolsInvokeRequest | CodeInterpretersToolsInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeCodeInterpreterResponse:
        """Executes code within an active code interpreter session in Amazon Bedrock AgentCore. This operation processes
        the provided code, runs it in a secure environment, and returns the execution results including output, errors,
        and generated visualizations. To execute code, you must specify the code interpreter identifier, session ID, and
        the code to run in the arguments parameter. The operation returns a stream containing the execution results,
        which can include text output, error messages, and data visualizations. This operation is subject to request
        rate limiting based on your account's service quotas. The following operations are related to
        InvokeCodeInterpreter: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session. This
                must match the identifier used when creating the session with StartCodeInterpreterSession.
            x_amzn_code_interpreter_session_id: The unique identifier of the code interpreter session to use. This must
                be an active session created with StartCodeInterpreterSession. If the session has expired or been
                stopped, the request will fail.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.invoke_code_interpreter(
                code_interpreter_identifier,
                x_amzn_code_interpreter_session_id=x_amzn_code_interpreter_session_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    def invoke_data_automation(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sync API: Invoke data automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceUnavailableException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.invoke_data_automation(x_amz_target, request_options=request_options))

    def invoke_data_automation_async(
        self,
        x_amz_target: XAmzTargetInvokeDataAutomationAsyncOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Async API: Invoke data automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.invoke_data_automation_async(x_amz_target, request_options=request_options)
        )

    def invoke_guardrail_checks(
        self,
        *,
        body: GuardrailChecksInvokeRequest | GuardrailChecksInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeGuardrailChecksResponse:
        """Evaluates messages against inline guardrail checks. You specify the check configurations directly in the
        request, and Amazon Bedrock returns per-check results with severity or confidence scores.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceUnavailableException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.invoke_guardrail_checks(body=body, request_options=request_options))

    def invoke_model_with_bidirectional_stream(
        self,
        model_id: str,
        *,
        body: InvokeModelWithBidirectionalStreamInput | InvokeModelWithBidirectionalStreamInputDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeModelWithBidirectionalStreamResponse:
        """Invoke the specified Amazon Bedrock model to run inference using the bidirectional stream. The response is
        returned in a stream that remains open for 8 minutes. A single session can contain multiple prompts and
        responses from the model. The prompts to the model are provided as audio files and the model's responses are
        spoken back to the user and transcribed. It is possible for users to interrupt the model's response with a new
        prompt, which will halt the response speech. The model will retain contextual awareness of the conversation
        while pivoting to respond to the new prompt.

        Args:
            model_id: The model ID or ARN of the model ID to use. Currently, only amazon.nova-sonic-v1:0 is supported.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException; ModelStreamErrorException
                ModelNotReadyException; ThrottlingException ModelTimeoutException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ServiceUnavailableException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ModelTimeoutException | ModelErrorException | ModelNotReadyException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.invoke_model_with_bidirectional_stream(
                model_id, body=body, request_options=request_options
            ),
        )

    def invoke_web_search(
        self,
        web_search_id: str,
        *,
        body: WebSearchInvokeRequest | WebSearchInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InvokeWebSearchOutput:
        """Searches the web and returns a ranked list of results. Each result includes a text extract from the page. You
        can filter the results by domain and by publication date. To use this operation, you must have the
        bedrock-agentcore:InvokeWebSearch permission on the resource
        arn:${Partition}:bedrock-agentcore:${Region}:aws:tool/web-search.v1.

        Args:
            web_search_id: The identifier of the web search tool to invoke. The Amazon Web Services-managed web search
                tool is web-search.v1.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | BedrockAgentcoreServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.invoke_web_search(web_search_id, body=body, request_options=request_options)
        )

    def list_actors(
        self,
        memory_id: str,
        *,
        body: MemoriesActorsRequest | MemoriesActorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListActorsOutput:
        """Lists all actors in an AgentCore Memory resource. We recommend using pagination to ensure that the operation
        returns quickly and successfully. To use this operation, you must have the bedrock-agentcore:ListActors
        permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list actors.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(self._with_raw_response.list_actors(memory_id, body=body, request_options=request_options))

    def list_agent_runtime_versions_by_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAgentRuntimeVersionsByCapacityProviderOutput:
        """Lists the agent runtime versions that are associated with a capacity provider. Use this operation to identify
        the runtimes you must disassociate before you can delete the capacity provider. Results are paginated; use the
        nextToken parameter to retrieve additional results.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_agent_runtime_versions_by_capacity_provider(
                capacity_provider_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_automated_reasoning_policy_test_results(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAutomatedReasoningPolicyTestResultsResponse:
        """Lists test results for an Automated Reasoning policy, showing how the policy performed against various test
        scenarios and validation checks.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose test results you want to
                list.
            build_workflow_id: The unique identifier of the build workflow whose test results you want to list.
            next_token: A pagination token from a previous request to continue listing test results from where the
                previous request left off.
            max_results: The maximum number of test results to return in a single response. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ThrottlingException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_automated_reasoning_policy_test_results(
                policy_arn,
                build_workflow_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_data_automation_library_entities(
        self,
        library_arn: str,
        entity_type: EntityTypeOrStr,
        *,
        body: (
            DataAutomationLibrariesEntityTypeEntitiesRequest
            | DataAutomationLibrariesEntityTypeEntitiesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataAutomationLibraryEntitiesResponse:
        """Lists all stored entities in the library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            entity_type: The entity type for which the entity list is requested
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_automation_library_entities(
                library_arn, entity_type, body=body, request_options=request_options
            ),
        )

    def list_foundation_model_agreement_offers(
        self,
        model_id: str,
        *,
        offer_type: OfferTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFoundationModelAgreementOffersResponse:
        """Get the offers associated with the specified model.

        Args:
            model_id: Model Id of the foundation model.
            offer_type: Type of offer associated with the model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_foundation_model_agreement_offers(
                model_id, offer_type=offer_type, request_options=request_options
            ),
        )

    def list_memory_extraction_jobs(
        self,
        memory_id: str,
        *,
        body: MemoriesExtractionJobsRequest | MemoriesExtractionJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMemoryExtractionJobsOutput:
        """Lists all long-term memory extraction jobs that are eligible to be started with optional filtering. To use
        this operation, you must have the bedrock-agentcore:ListMemoryExtractionJobs permission.

        Args:
            memory_id: The unique identifier of the memory to list extraction jobs for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_memory_extraction_jobs(memory_id, body=body, request_options=request_options)
        )

    def list_model_invocation_jobs(
        self,
        *,
        submit_time_after: RFC3339DateTime | None = None,
        submit_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockOperationsApiOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListModelInvocationJobsResponse:
        """Lists all batch inference jobs in the account. For more information, see View details about a batch inference
        job.

        Args:
            submit_time_after: Specify a time to filter for batch inference jobs that were submitted after the time you
                specify.
            submit_time_before: Specify a time to filter for batch inference jobs that were submitted before the time
                you specify.
            status_equals: Specify a status to filter for batch inference jobs whose statuses match the string you
                specify. The following statuses are possible: Submitted – This job has been submitted to a queue for
                validation. Validating – This job is being validated for the requirements described in Format and upload
                your batch inference data. The criteria include the following: Your IAM service role has access to the
                Amazon S3 buckets containing your files. Your files are .jsonl files and each individual record is a
                JSON object in the correct format. Note that validation doesn't check if the modelInput value matches
            name_contains: Specify a string to filter for batch inference jobs whose names contain the string.
            max_results: The maximum number of results to return. If there are more results than the number that you
                specify, a nextToken value is returned. Use the nextToken in a request to return the next batch of
                results.
            next_token: If there were more results than the value you specified in the maxResults field in a previous
                ListModelInvocationJobs request, the response would have returned a nextToken value. To see the next
                batch of results, send the nextToken value in another request.
            sort_by: An attribute by which to sort the results.
            sort_order: Specifies whether to sort the results by ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_model_invocation_jobs(
                submit_time_after=submit_time_after,
                submit_time_before=submit_time_before,
                status_equals=status_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def list_payment_connectors(
        self,
        payment_manager_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPaymentConnectorsResponse:
        """Lists all payment connectors for a specified payment manager.

        Args:
            payment_manager_id: The unique identifier of the payment manager whose connectors to list.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_payment_connectors(
                payment_manager_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_policy_engine_summaries(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyEngineSummariesResponse:
        """Retrieves a paginated list of metadata-only policy engine summaries without decrypting customer content. This
        lightweight read operation returns resource identifiers, status, and timestamps for each policy engine, but does
        not include descriptions or status reasons. Because this operation does not require access to the customer's KMS
        key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            next_token: A pagination token returned from a previous ListPolicyEngineSummaries call. Use this token to
                retrieve the next page of results when the response is paginated.
            max_results: The maximum number of policy engine summaries to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_policy_engine_summaries(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_policy_generation_assets(
        self,
        policy_generation_id: str,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyGenerationAssetsResponse:
        """Retrieves a list of generated policy assets from a policy generation request within the AgentCore Policy
        system. This operation returns the actual Dogwood policies and related artifacts produced by the AI-powered
        policy generation process, allowing users to review and select from multiple generated policy options.

        Args:
            policy_generation_id: The unique identifier of the policy generation request whose assets are to be
                retrieved. This must be a valid generation ID from a previous StartPolicyGeneration call that has
                completed processing.
            policy_engine_id: The unique identifier of the policy engine associated with the policy generation request.
                This provides the context for the generation operation and ensures assets are retrieved from the correct
                policy engine.
            next_token: A pagination token returned from a previous ListPolicyGenerationAssets call. Use this token to
                retrieve the next page of assets when the response is paginated due to large numbers of generated policy
                options.
            max_results: The maximum number of policy generation assets to return in a single response. If not
                specified, the default is 10 assets per page, with a maximum of 100 per page. This helps control
                response size when dealing with policy generations that produce many alternative policy options.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_policy_generation_assets(
                policy_generation_id,
                policy_engine_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_policy_generation_summaries(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyGenerationSummariesResponse:
        """Retrieves a paginated list of metadata-only policy generation summaries within a policy engine without
        decrypting customer content. This lightweight read operation returns resource identifiers, status, timestamps,
        and findings for each policy generation, but does not include status reasons. Because this operation does not
        require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration
        scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy generation summaries to retrieve.
            next_token: A pagination token returned from a previous ListPolicyGenerationSummaries call. Use this token
                to retrieve the next page of results when the response is paginated.
            max_results: The maximum number of policy generation summaries to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_policy_generation_summaries(
                policy_engine_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_policy_summaries(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        target_resource_scope: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicySummariesResponse:
        """Retrieves a paginated list of metadata-only policy summaries within a policy engine without decrypting
        customer content. This lightweight read operation returns resource identifiers, status, and timestamps for each
        policy, but does not include policy definitions, descriptions, or status reasons. Because this operation does
        not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration
        scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy summaries to retrieve.
            next_token: A pagination token returned from a previous ListPolicySummaries call. Use this token to retrieve
                the next page of results when the response is paginated.
            max_results: The maximum number of policy summaries to return in a single response.
            target_resource_scope: Optional filter to list policy summaries that apply to a specific resource scope or
                resource type. This helps narrow down results to those relevant for particular Amazon Web Services
                resources, agent tools, or operational contexts within the policy engine ecosystem.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_policy_summaries(
                policy_engine_id,
                next_token=next_token,
                max_results=max_results,
                target_resource_scope=target_resource_scope,
                request_options=request_options,
            ),
        )

    def list_tags_for_resource(
        self,
        *,
        body: (
            ListTagsForResourceRequestListTagsForResource | ListTagsForResourceRequestListTagsForResourceDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTagsForResourceResponse:
        """List the tags associated with the specified resource. For more information, see Tagging resources in the
        Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(body=body, request_options=request_options))

    def list_tags_for_resource_amazon_bedrock_operations_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> BedrockAgentListTagsForResourceResponse:
        """List all the tags for the resource you specify.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to list tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_amazon_bedrock_operations_api(
                resource_arn, request_options=request_options
            ),
        )

    def list_tags_for_resource_amazon_bedrock_operations_api_post(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List tags for an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_amazon_bedrock_operations_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    def optimize_prompt(
        self,
        *,
        body: OptimizePromptRequest | OptimizePromptRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> OptimizePromptResponse:
        """Optimizes a prompt for the task that you specify. For more information, see Optimize a prompt in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException DependencyFailedException InternalServerException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DependencyFailedException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                BadGatewayException | RawError``."""
        return unwrap(self._with_raw_response.optimize_prompt(body=body, request_options=request_options))

    def put_account_data_retention(
        self,
        *,
        body: DataRetentionRequest | DataRetentionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutAccountDataRetentionResponse:
        """Sets the account-wide data retention mode for Amazon Bedrock.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.put_account_data_retention(body=body, request_options=request_options))

    def put_use_case_for_model_access(
        self,
        *,
        body: UseCaseForModelAccessRequest | UseCaseForModelAccessRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Put usecase for model access.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.put_use_case_for_model_access(body=body, request_options=request_options))

    def register_marketplace_model_endpoint(
        self,
        endpoint_identifier: str,
        *,
        body: (
            MarketplaceModelEndpointsRegistrationRequest | MarketplaceModelEndpointsRegistrationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterMarketplaceModelEndpointResponse:
        """Registers an existing Amazon SageMaker endpoint with Amazon Bedrock Marketplace, allowing it to be used with
        Amazon Bedrock APIs.

        Args:
            endpoint_identifier: The ARN of the Amazon SageMaker endpoint you want to register with Amazon Bedrock
                Marketplace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.register_marketplace_model_endpoint(
                endpoint_identifier, body=body, request_options=request_options
            ),
        )

    def rerank(
        self,
        *,
        body: RerankRequest | RerankRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RerankResponse:
        """Reranks the relevance of sources based on queries. For more information, see Improve the relevance of query
        responses with a reranker model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(self._with_raw_response.rerank(body=body, request_options=request_options))

    def retrieve(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesRetrieveRequest | KnowledgebasesRetrieveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RetrieveResponse:
        """Queries a knowledge base and retrieves information from it.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(self._with_raw_response.retrieve(knowledge_base_id, body=body, request_options=request_options))

    def retrieve_and_generate(
        self,
        *,
        body: RetrieveAndGenerateRequest | RetrieveAndGenerateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RetrieveAndGenerateResponse:
        """Queries a knowledge base and generates responses based on the retrieved results and using the specified
        foundation model or inference profile. The response only cites sources that are relevant to the query. This API
        cannot be used with managed knowledge bases. Use AgenticRetrieveStream or Retrieve with managed knowledge bases.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(self._with_raw_response.retrieve_and_generate(body=body, request_options=request_options))

    def retrieve_and_generate_stream(
        self,
        *,
        body: RetrieveAndGenerateStreamRequest | RetrieveAndGenerateStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RetrieveAndGenerateStreamResponse:
        """Queries a knowledge base and generates responses based on the retrieved results, with output in streaming
        format. This API cannot be used with managed knowledge bases. Use AgenticRetrieveStream or Retrieve with managed
        knowledge bases. The CLI doesn't support streaming operations in Amazon Bedrock, including
        InvokeModelWithResponseStream. This operation requires permission for the bedrock:RetrieveAndGenerate action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(self._with_raw_response.retrieve_and_generate_stream(body=body, request_options=request_options))

    def retrieve_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesRetrieveRequest | MemoriesRetrieveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RetrieveMemoryRecordsOutput:
        """Searches for and retrieves memory records from an AgentCore Memory resource based on specified search
        criteria. We recommend using pagination to ensure that the operation returns quickly and successfully. To use
        this operation, you must have the bedrock-agentcore:RetrieveMemoryRecords permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to retrieve memory records.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_memory_records(memory_id, body=body, request_options=request_options)
        )

    def rotate_payment_connector_credentials(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        body: (
            PaymentsManagersConnectorsRotateCredentialsRequest
            | PaymentsManagersConnectorsRotateCredentialsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RotatePaymentConnectorCredentialsResponse:
        """Replaces the service-managed credentials of a payment connector with newly issued credentials. Use this
        operation only for payment connectors with a provisionMode of QUICK_CREATE. For payment connectors with a
        provisionMode of MANUAL, call UpdatePaymentCredentialProvider instead after rotating credentials with the
        payment provider directly. The rotation finishes before the response is returned, and only one rotation runs at
        a time for a given payment connector. When it succeeds, the new credential is in effect and the payment
        connector stays in the READY state. When it fails, an error is returned, the payment connector and its existing
        credential are left unchanged, and you can retry the request. Rotation replaces the credential on the
        connector's credential provider, so every payment connector that uses that provider is affected. Replace any
        copy of the previous credential that you use outside AgentCore.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector whose credentials you want to rotate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.rotate_payment_connector_credentials(
                payment_manager_id, payment_connector_id, body=body, request_options=request_options
            ),
        )

    def save_browser_session_profile(
        self,
        profile_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowserProfilesSaveRequest | BrowserProfilesSaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SaveBrowserSessionProfileResponse:
        """Saves the current state of a browser session as a reusable profile in Amazon Bedrock AgentCore. A browser
        profile captures persistent browser data such as cookies and local storage from an active session, enabling you
        to reuse this data in future browser sessions. To save a browser session profile, you must specify the profile
        identifier, browser identifier, and session ID. The session must be active when saving the profile. Once saved,
        the profile can be used with the StartBrowserSession operation to initialize new sessions with the stored
        browser state. Browser profiles are useful for scenarios that require persistent authentication, maintaining
        user preferences across sessions, or continuing tasks that depend on previously stored browser data. The
        following operations are related to SaveBrowserSessionProfile: StartBrowserSession GetBrowserSession

        Args:
            profile_identifier: The unique identifier for the browser profile. This identifier is used to reference the
                profile when starting new browser sessions. The identifier must follow the pattern of an alphanumeric
                name (up to 48 characters) followed by a hyphen and a 10-character alphanumeric suffix.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.save_browser_session_profile(
                profile_identifier,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    def search_registry_records(
        self,
        *,
        body: RegistryRecordsSearchRequest | RegistryRecordsSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchRegistryRecordsResponse:
        """Searches for registry records using semantic, lexical, or hybrid queries. Returns metadata for matching
        records ordered by relevance within the specified registry.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.search_registry_records(body=body, request_options=request_options))

    def start_automated_reasoning_policy_build_workflow(
        self,
        policy_arn: str,
        build_workflow_type: BuildWorkflowTypeAmazonBedrockOperationsApiOrStr,
        *,
        x_amz_client_token: str | None = None,
        body: (
            AutomatedReasoningPolicyBuildWorkflowSource | AutomatedReasoningPolicyBuildWorkflowSourceDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAutomatedReasoningPolicyBuildWorkflowResponse:
        """Starts a new build workflow for an Automated Reasoning policy. This initiates the process of analyzing source
        documents and generating policy rules, variables, and types.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to start the build
                workflow.
            build_workflow_type: The type of build workflow to start (e.g., DOCUMENT_INGESTION for processing new
                documents, POLICY_REPAIR for fixing existing policies).
            x_amz_client_token: A unique, case-sensitive identifier to ensure that the operation completes no more than
                once. If this token matches a previous request, Amazon Bedrock ignores the request but doesn't return an
                error.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceInUseException; ServiceQuotaExceededException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.start_automated_reasoning_policy_build_workflow(
                policy_arn,
                build_workflow_type,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    def start_automated_reasoning_policy_test_workflow(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest
            | AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAutomatedReasoningPolicyTestWorkflowResponse:
        """Initiates a test workflow to validate Automated Reasoning policy tests. The workflow executes the specified
        tests against the policy and generates validation results.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to test.
            build_workflow_id: The build workflow identifier. The build workflow must show a COMPLETED status before
                running tests.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceInUseException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``ResourceInUseException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.start_automated_reasoning_policy_test_workflow(
                policy_arn, build_workflow_id, body=body, request_options=request_options
            ),
        )

    def start_memory_extraction_job(
        self,
        memory_id: str,
        *,
        body: MemoriesExtractionJobsStartRequest | MemoriesExtractionJobsStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartMemoryExtractionJobOutput:
        """Starts a memory extraction job that processes events that failed extraction previously in an AgentCore Memory
        resource and produces structured memory records. When earlier extraction attempts have left events unprocessed,
        this job will pick up and extract those as well. To use this operation, you must have the
        bedrock-agentcore:StartMemoryExtractionJob permission.

        Args:
            memory_id: The unique identifier of the memory for which to start extraction jobs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.start_memory_extraction_job(memory_id, body=body, request_options=request_options)
        )

    def stop_runtime_session(
        self,
        agent_runtime_arn: str,
        x_amzn_bedrock_agent_core_runtime_session_id: str,
        *,
        qualifier: str | None = None,
        body: RuntimesStopruntimesessionRequest | RuntimesStopruntimesessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StopRuntimeSessionResponse:
        """Stops a session that is running in an running AgentCore Runtime agent.

        Args:
            agent_runtime_arn: The ARN of the agent that contains the session that you want to stop.
            x_amzn_bedrock_agent_core_runtime_session_id: The ID of the session that you want to stop.
            qualifier: Optional qualifier to specify an agent alias, such as prodcode&gt; or dev. If you don't provide a
                value, the DEFAULT alias is used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; RetryableConflictException InternalServerException
                ResourceNotFoundException RuntimeClientError ServiceQuotaExceededException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RuntimeClientError | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.stop_runtime_session(
                agent_runtime_arn,
                x_amzn_bedrock_agent_core_runtime_session_id,
                qualifier=qualifier,
                body=body,
                request_options=request_options,
            ),
        )

    def submit_registry_record_for_approval(
        self, registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> SubmitRegistryRecordForApprovalResponse:
        """Submits a registry record for approval. This transitions the record from DRAFT status to PENDING_APPROVAL
        status. If the registry has auto-approval enabled, the record is automatically approved.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to submit for approval. You can specify either the Amazon
                Resource Name (ARN) or the ID of the record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.submit_registry_record_for_approval(
                registry_id, record_id, request_options=request_options
            ),
        )

    def synchronize_gateway_targets(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysSynchronizeTargetsRequest | GatewaysSynchronizeTargetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SynchronizeGatewayTargetsResponse:
        """Synchronizes the gateway targets by fetching the latest tool definitions from the target endpoints. You
        cannot synchronize a target that is in a pending authorization state (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH,
        or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete or fail before synchronizing. You cannot
        synchronize a target that has a static tool schema (mcpToolSchema) configured. Remove the static schema through
        an UpdateGatewayTarget call to enable dynamic tool synchronization.

        Args:
            gateway_identifier: The gateway Identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.synchronize_gateway_targets(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    def tag_resource(
        self,
        *,
        body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate tags with a resource. For more information, see Tagging resources in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                TooManyTagsException; ValidationException ``error`` is ``TooManyTagsException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(body=body, request_options=request_options))

    def tag_resource_amazon_bedrock_operations_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate tags with a resource. For more information, see Tagging resources in the Amazon Bedrock User Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_amazon_bedrock_operations_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    def tag_resource_amazon_bedrock_operations_api_variant_dygmkn(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Tag an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_amazon_bedrock_operations_api_variant_dygmkn(
                x_amz_target, request_options=request_options
            ),
        )

    def untag_resource(
        self,
        *,
        body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove one or more tags from a resource. For more information, see Tagging resources in the Amazon Bedrock
        User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(body=body, request_options=request_options))

    def untag_resource_amazon_bedrock_operations_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Remove tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource from which to remove tags.
            tag_keys: A list of keys of the tags to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_amazon_bedrock_operations_api(
                resource_arn, tag_keys, request_options=request_options
            ),
        )

    def untag_resource_amazon_bedrock_operations_api_post(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Untag an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_amazon_bedrock_operations_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    def update_automated_reasoning_policy_annotations(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest
            | AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateAutomatedReasoningPolicyAnnotationsResponse:
        """Updates the annotations for an Automated Reasoning policy build workflow. This allows you to modify extracted
        rules, variables, and types before finalizing the policy.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to
                update.
            build_workflow_id: The unique identifier of the build workflow whose annotations you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_automated_reasoning_policy_annotations(
                policy_arn, build_workflow_id, body=body, request_options=request_options
            ),
        )

    def update_memory(
        self,
        memory_id: str,
        *,
        body: MemoriesUpdateRequest | MemoriesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateMemoryOutput:
        """Update an Amazon Bedrock AgentCore Memory resource memory.

        Args:
            memory_id: The unique identifier of the memory to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceException
                ServiceQuotaExceededException ThrottledException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | BedrockAgentcoreControlThrottledException |
                BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(self._with_raw_response.update_memory(memory_id, body=body, request_options=request_options))

    def update_registry_record_status(
        self,
        registry_id: str,
        record_id: str,
        *,
        body: RegistriesRecordsStatusRequest | RegistriesRecordsStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRegistryRecordStatusResponse:
        """Updates the status of a registry record. Use this operation to approve, reject, or deprecate a registry
        record.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to update the status for. You can specify either the Amazon
                Resource Name (ARN) or the ID of the record.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_registry_record_status(
                registry_id, record_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def agentic_retrieve_stream(
        self,
        *,
        body: AgenticRetrieveStreamRequest | AgenticRetrieveStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AgenticRetrieveStreamResponse:
        """Retrieves information from one or more knowledge bases using an agentic approach. Agentic retrieval uses a
        foundation model to intelligently decompose complex queries into sub-queries and iteratively retrieve relevant
        information from your knowledge bases. This approach improves retrieval accuracy for complex, multi-step
        questions that a single retrieval pass might not fully address. The operation returns results through a stream
        that includes retrieval results, trace events for visibility into the process, and a generated response
        synthesized from the results by default, which can be turned off.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(await self._with_raw_response.agentic_retrieve_stream(body=body, request_options=request_options))

    async def apply_guardrail(
        self,
        guardrail_identifier: str,
        guardrail_version: str,
        *,
        body: GuardrailVersionApplyRequest | GuardrailVersionApplyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApplyGuardrailResponse:
        """The action to apply a guardrail. For troubleshooting some of the common errors you might encounter when using
        the ApplyGuardrail API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon Bedrock User Guide

        Args:
            guardrail_identifier: The guardrail identifier used in the request to apply the guardrail.
            guardrail_version: The guardrail version used in the request to apply the guardrail.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ServiceUnavailableException ThrottlingException
                ``error`` is ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.apply_guardrail(
                guardrail_identifier, guardrail_version, body=body, request_options=request_options
            ),
        )

    async def cancel_automated_reasoning_policy_build_workflow(
        self, policy_arn: str, build_workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels a running Automated Reasoning policy build workflow. This stops the policy generation process and
        prevents further processing of the source documents.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to cancel.
            build_workflow_id: The unique identifier of the build workflow to cancel. You can get this ID from the
                StartAutomatedReasoningPolicyBuildWorkflow response or by listing build workflows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_automated_reasoning_policy_build_workflow(
                policy_arn, build_workflow_id, request_options=request_options
            ),
        )

    async def check_ingested_document_acl(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest
            | KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CheckIngestedDocumentAclResponse:
        """Checks whether a user has access to a specific document by verifying against the ingested access control list
        (ACL) in a knowledge base. Use this operation to validate that document-level access control is working as
        expected after ingestion. To use this operation, you must have the bedrock:CheckIngestedDocumentAcl permission.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.check_ingested_document_acl(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    async def copy_blueprint_stage(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsCopyStageRequest | BlueprintsCopyStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Copies a Blueprint from one stage to another

        Args:
            blueprint_arn: Blueprint to be copied
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.copy_blueprint_stage(
                blueprint_arn, body=body, request_options=request_options
            ),
        )

    async def count_tokens(
        self,
        model_id: str,
        *,
        body: ModelCountTokensRequest | ModelCountTokensRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CountTokensResponse:
        """Returns the token count for a given inference request. This operation helps you estimate token usage before
        sending requests to foundation models by returning the token count that would be used if the same input were
        sent to the model in an inference request. Token counting is model-specific because different models use
        different tokenization strategies. The token count returned by this operation will match the token count that
        would be charged if the same input were sent to the model in an InvokeModel or Converse request. You can use
        this operation to: Estimate costs before sending inference requests. Optimize prompts to fit within token
        limits. Plan for token usage in your applications. This operation accepts the same input formats as InvokeModel
        and Converse, allowing you to count tokens for both raw text inputs and structured conversation formats. The
        following operations are related to CountTokens: InvokeModel - Sends inference requests to foundation models
        Converse - Sends conversation-based inference requests to foundation models

        Args:
            model_id: The unique identifier or ARN of the foundation model to use for token counting. Each model
                processes tokens differently, so the token count is specific to the model you specify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.count_tokens(model_id, body=body, request_options=request_options))

    async def create_automated_reasoning_policy_version(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateAutomatedReasoningPolicyVersionResponse:
        """Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy
        rules while maintaining previous versions for rollback or comparison purposes.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; TooManyTagsException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_automated_reasoning_policy_version(
                policy_arn, body=body, request_options=request_options
            ),
        )

    async def create_foundation_model_agreement(
        self,
        *,
        body: CreateFoundationModelAgreementRequest | CreateFoundationModelAgreementRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFoundationModelAgreementResponse:
        """Request a model access agreement for the specified model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_foundation_model_agreement(body=body, request_options=request_options)
        )

    async def create_model_invocation_job(
        self,
        *,
        body: ModelInvocationJobRequest | ModelInvocationJobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateModelInvocationJobResponse:
        """Creates a batch inference job to invoke a model on multiple prompts. Format your data according to Format
        your inference data and upload it to an Amazon S3 bucket. For more information, see Process multiple prompts
        with batch inference. The response returns a jobArn that you can use to stop or get details about the job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ServiceQuotaExceededException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_model_invocation_job(body=body, request_options=request_options)
        )

    async def delete_foundation_model_agreement(
        self,
        *,
        body: DeleteFoundationModelAgreementRequest | DeleteFoundationModelAgreementRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete the model access agreement for the specified model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_foundation_model_agreement(body=body, request_options=request_options)
        )

    async def delete_memory(
        self,
        memory_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteMemoryOutput:
        """Deletes an Amazon Bedrock AgentCore Memory resource. When you delete a memory resource, it is permanently
        removed.

        Args:
            memory_id: The unique identifier of the memory to delete.
            client_token: A client token is used for keeping track of idempotent requests. It can contain a session id
                which can be around 250 chars, combined with a unique Amazon Web Services identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException |
                BedrockAgentcoreControlThrottledException | BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_memory(
                memory_id, client_token=client_token, request_options=request_options
            ),
        )

    async def deregister_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deregisters an endpoint for a model from Amazon Bedrock Marketplace. This operation removes the endpoint's
        association with Amazon Bedrock but does not delete the underlying Amazon SageMaker endpoint.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to deregister.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_marketplace_model_endpoint(
                endpoint_arn, request_options=request_options
            ),
        )

    async def export_automated_reasoning_policy_version(
        self, policy_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ExportAutomatedReasoningPolicyVersionResponse:
        """Exports the policy definition for an Automated Reasoning policy version. Returns the complete policy
        definition including rules, variables, and custom variable types in a structured format.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to export. Can be either the
                unversioned ARN for the draft policy or a versioned ARN for a specific policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.export_automated_reasoning_policy_version(
                policy_arn, request_options=request_options
            ),
        )

    async def generate_query(
        self,
        *,
        body: GenerateQueryRequest | GenerateQueryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GenerateQueryResponse:
        """Generates an SQL query from a natural language query. For more information, see Generate a query for
        structured data in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(await self._with_raw_response.generate_query(body=body, request_options=request_options))

    async def get_account_data_retention(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAccountDataRetentionResponse:
        """Returns the account-wide data retention mode for Amazon Bedrock.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_account_data_retention(request_options=request_options))

    async def get_automated_reasoning_policy_annotations(
        self, policy_arn: str, build_workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyAnnotationsResponse:
        """Retrieves the current annotations for an Automated Reasoning policy build workflow. Annotations contain
        corrections to the rules, variables and types to be applied to the policy.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to
                retrieve.
            build_workflow_id: The unique identifier of the build workflow whose annotations you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_automated_reasoning_policy_annotations(
                policy_arn, build_workflow_id, request_options=request_options
            ),
        )

    async def get_automated_reasoning_policy_build_workflow_result_assets(
        self,
        policy_arn: str,
        build_workflow_id: str,
        asset_type: AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr,
        *,
        asset_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse:
        """Retrieves the resulting assets from a completed Automated Reasoning policy build workflow, including build
        logs, quality reports, and generated policy artifacts.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow assets you
                want to retrieve.
            build_workflow_id: The unique identifier of the build workflow whose result assets you want to retrieve.
            asset_type: The type of asset to retrieve (e.g., BUILD_LOG, QUALITY_REPORT, POLICY_DEFINITION,
                GENERATED_TEST_CASES, POLICY_SCENARIOS, FIDELITY_REPORT, ASSET_MANIFEST, SOURCE_DOCUMENT).
            asset_id: The unique identifier of the specific asset to retrieve when multiple assets of the same type
                exist. This is required when retrieving SOURCE_DOCUMENT assets, as multiple source documents may have
                been used in the workflow. The asset ID can be obtained from the asset manifest.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_automated_reasoning_policy_build_workflow_result_assets(
                policy_arn, build_workflow_id, asset_type, asset_id=asset_id, request_options=request_options
            ),
        )

    async def get_automated_reasoning_policy_next_scenario(
        self, policy_arn: str, build_workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAutomatedReasoningPolicyNextScenarioResponse:
        """Retrieves the next test scenario for validating an Automated Reasoning policy. This is used during the
        interactive policy refinement process to test policy behavior.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which you want to get the
                next test scenario.
            build_workflow_id: The unique identifier of the build workflow associated with the test scenarios.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_automated_reasoning_policy_next_scenario(
                policy_arn, build_workflow_id, request_options=request_options
            ),
        )

    async def get_automated_reasoning_policy_test_result(
        self,
        policy_arn: str,
        build_workflow_id: str,
        test_case_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAutomatedReasoningPolicyTestResultResponse:
        """Retrieves the test result for a specific Automated Reasoning policy test. Returns detailed validation
        findings and execution status.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy.
            build_workflow_id: The build workflow identifier. The build workflow must display a COMPLETED status to get
                results.
            test_case_id: The unique identifier of the test for which to retrieve results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_automated_reasoning_policy_test_result(
                policy_arn, build_workflow_id, test_case_id, request_options=request_options
            ),
        )

    async def get_blueprint_optimization_status(
        self, invocation_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBlueprintOptimizationStatusResponse:
        """API used to get blueprint optimization status.

        Args:
            invocation_arn: Invocation arn.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_blueprint_optimization_status(
                invocation_arn, request_options=request_options
            ),
        )

    async def get_data_automation_library_entity(
        self,
        library_arn: str,
        entity_type: EntityTypeOrStr,
        entity_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDataAutomationLibraryEntityResponse:
        """Gets an existing entity based on entity type from the library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            entity_type: The entity type for which the entity is requested
            entity_id: Unique identifier for the entity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_automation_library_entity(
                library_arn, entity_type, entity_id, request_options=request_options
            ),
        )

    async def get_data_automation_status(
        self,
        x_amz_target: XAmzTargetGetDataAutomationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """API used to get data automation status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_automation_status(x_amz_target, request_options=request_options)
        )

    async def get_document_content(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        document_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest
            | KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDocumentContentResponse:
        """Retrieves the content of an ingested document from a knowledge base, or of an image embedded in the document.
        Returns a pre-signed URL for downloading the content. Use this operation to display the source of a Retrieve
        result.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            document_id: The unique identifier of the document to retrieve content for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_document_content(
                knowledge_base_id, data_source_id, document_id, body=body, request_options=request_options
            ),
        )

    async def get_execution_flow_snapshot(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetExecutionFlowSnapshotResponse:
        """Retrieves the flow definition snapshot used for a flow execution. The snapshot represents the flow metadata
        and definition as it existed at the time the execution was started. Note that even if the flow is edited after
        an execution starts, the snapshot connected to the execution remains unchanged. Flow executions is in preview
        release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the flow execution.
            execution_identifier: The unique identifier of the flow execution.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_execution_flow_snapshot(
                flow_identifier, flow_alias_identifier, execution_identifier, request_options=request_options
            ),
        )

    async def get_foundation_model_availability(
        self, model_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFoundationModelAvailabilityResponse:
        """Get information about the Foundation model availability.

        Args:
            model_id: The model Id of the foundation model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_foundation_model_availability(model_id, request_options=request_options)
        )

    async def get_ingested_document_acl(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesGetIngestedDocumentAclRequest
            | KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIngestedDocumentAclResponse:
        """Retrieves the ingested access control list (ACL) for a specific document in a knowledge base. Use this
        operation to inspect the allow and deny lists that were ingested for a document to troubleshoot access control
        issues. To use this operation, you must have the bedrock:GetIngestedDocumentAcl permission.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_ingested_document_acl(
                knowledge_base_id, data_source_id, body=body, request_options=request_options
            ),
        )

    async def get_memory(
        self, memory_id: str, *, view: ViewOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMemoryOutput:
        """Retrieve an existing Amazon Bedrock AgentCore Memory resource.

        Args:
            memory_id: The unique identifier of the memory to retrieve.
            view: The level of detail to return for the memory.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ThrottledException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | BedrockAgentcoreControlThrottledException |
                BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(await self._with_raw_response.get_memory(memory_id, view=view, request_options=request_options))

    async def get_memory_record2(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMemoryRecordOutput:
        """Retrieves a specific memory record from an AgentCore Memory resource. To use this operation, you must have
        the bedrock-agentcore:GetMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the memory record.
            memory_record_id: The identifier of the memory record to retrieve.
            namespace: The namespace of the memory record to retrieve. This value is used for IAM condition key
                authorization.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_memory_record2(
                memory_id, memory_record_id, namespace=namespace, request_options=request_options
            ),
        )

    async def get_model_invocation_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetModelInvocationJobResponse:
        """Gets details about a batch inference job. For more information, see Monitor batch inference jobs

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the batch inference job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_model_invocation_job(job_identifier, request_options=request_options)
        )

    async def get_policy_engine_summary(
        self, policy_engine_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicyEngineSummaryResponse:
        """Retrieves a metadata-only summary of a specific policy engine without decrypting customer content. This
        lightweight read operation returns resource identifiers, status, timestamps, and the encryption key ARN, but
        does not include the description or status reasons. Because this operation does not require access to the
        customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only
        metadata is needed.

        Args:
            policy_engine_id: The unique identifier of the policy engine to retrieve the summary for. This must be a
                valid policy engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_policy_engine_summary(policy_engine_id, request_options=request_options)
        )

    async def get_policy_generation_summary(
        self,
        policy_generation_id: str,
        policy_engine_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPolicyGenerationSummaryResponse:
        """Retrieves a metadata-only summary of a specific policy generation request without decrypting customer
        content. This lightweight read operation returns resource identifiers, status, timestamps, and findings, but
        does not include status reasons. Because this operation does not require access to the customer's KMS key, it is
        suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            policy_generation_id: The unique identifier of the policy generation request to retrieve the summary for.
            policy_engine_id: The identifier of the policy engine associated with the policy generation request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_policy_generation_summary(
                policy_generation_id, policy_engine_id, request_options=request_options
            ),
        )

    async def get_policy_summary(
        self, policy_engine_id: str, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPolicySummaryResponse:
        """Retrieves a metadata-only summary of a specific policy without decrypting customer content. This lightweight
        read operation returns resource identifiers, status, and timestamps, but does not include the policy definition,
        description, or status reasons. Because this operation does not require access to the customer's KMS key, it is
        suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to retrieve the summary for.
            policy_id: The unique identifier of the policy to retrieve the summary for. This must be a valid policy ID
                that exists within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_policy_summary(
                policy_engine_id, policy_id, request_options=request_options
            ),
        )

    async def get_use_case_for_model_access(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetUseCaseForModelAccessResponse:
        """Get usecase for model access.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_use_case_for_model_access(request_options=request_options))

    async def ingest_data(
        self,
        memory_id: str,
        *,
        body: MemoriesIngestRequest | MemoriesIngestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IngestDataOutput:
        """Submits content directly for ingestion to generate long-term memory records in a AgentCore Memory resource.
        To use this operation, you must have the bedrock-agentcore:IngestData permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource to ingest content into.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(await self._with_raw_response.ingest_data(memory_id, body=body, request_options=request_options))

    async def invoke_agent(
        self,
        agent_id: str,
        agent_alias_id: str,
        session_id: str,
        *,
        x_amz_source_arn: str | None = None,
        body: (
            AgentsAgentAliasesSessionsSessionIdTextRequest | AgentsAgentAliasesSessionsSessionIdTextRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeAgentResponse:
        """Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For
        capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can
        continue to use the service as normal. For more information, see Amazon Bedrock Agents Classic availability
        change. Sends a prompt for the agent to process and respond to. Note the following fields for the request: To
        continue the same conversation with an agent, use the same sessionId value in the request. To activate trace
        enablement, turn enableTrace to true. Trace enablement helps you follow the agent's reasoning process that led
        it to the information it processed, the actions it took, and the final result it yielded. For more information,
        see Trace enablement. End a conversation by setting endSession to true. In the sessionState object, you can
        include attributes for the session or prompt or, if you configured an action group to return control, results
        from invocation of the action group. The response contains both chunk and trace attributes. The final response
        is returned in the bytes field of the chunk object. The InvokeAgent returns one chunk for the entire
        interaction. The

        Args:
            agent_id: The unique identifier of the agent to use.
            agent_alias_id: The alias of the agent to use.
            session_id: The unique identifier of the session. Use the same value across requests to continue the same
                conversation.
            x_amz_source_arn: The ARN of the resource making the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException;
                ModelNotReadyException InternalServerException ResourceNotFoundException ServiceQuotaExceededException;
                ValidationException ThrottlingException ``error`` is ``ServiceQuotaExceededException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | DependencyFailedException |
                ThrottlingException | BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_agent(
                agent_id,
                agent_alias_id,
                session_id,
                x_amz_source_arn=x_amz_source_arn,
                body=body,
                request_options=request_options,
            ),
        )

    async def invoke_agent_runtime_command(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        account_id: str | None = None,
        accept: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        body: InvokeAgentRuntimeCommandRequestBody | InvokeAgentRuntimeCommandRequestBodyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeAgentRuntimeCommandResponse:
        """Executes a command in a runtime session container and streams the output back to the caller. This operation
        allows you to run shell commands within the agent runtime environment and receive real-time streaming responses
        including standard output and standard error. To invoke a command, you must specify the agent runtime ARN and a
        runtime session ID. The command execution supports streaming responses, allowing you to receive output as it
        becomes available through contentStart, contentDelta, and contentStop events. To use this operation, you must
        have the bedrock-agentcore:InvokeAgentRuntimeCommand permission.

        Args:
            agent_runtime_arn: The Amazon Resource Name (ARN) of the agent runtime on which to execute the command. This
                identifies the specific agent runtime environment where the command will run.
            qualifier: The qualifier to use for the agent runtime. This is an endpoint name that points to a specific
                version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime.
            account_id: The identifier of the Amazon Web Services account for the agent runtime resource. This parameter
                is required when you specify an agent ID instead of the full ARN for agentRuntimeArn.
            accept: The desired MIME type for the response from the agent runtime command. This tells the agent runtime
                what format to use for the response data. Common values include application/json for JSON data.
            x_amzn_bedrock_agent_core_runtime_session_id: The unique identifier of the runtime session in which to
                execute the command. This session ID is used to maintain state and context across multiple command
                invocations.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            tracestate: The trace state information for distributed tracing.
            baggage: Additional context information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException RetryableConflictException
                RuntimeClientError ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | RetryableConflictException | RuntimeClientError | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_agent_runtime_command(
                agent_runtime_arn,
                qualifier=qualifier,
                account_id=account_id,
                accept=accept,
                x_amzn_bedrock_agent_core_runtime_session_id=x_amzn_bedrock_agent_core_runtime_session_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                tracestate=tracestate,
                baggage=baggage,
                body=body,
                request_options=request_options,
            ),
        )

    async def invoke_blueprint_optimization_async(
        self,
        *,
        body: InvokeBlueprintOptimizationAsyncRequest | InvokeBlueprintOptimizationAsyncRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeBlueprintOptimizationAsyncResponse:
        """Invoke an async job to perform Blueprint Optimization

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockDataAutomationValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_blueprint_optimization_async(
                body=body, request_options=request_options
            ),
        )

    async def invoke_code_interpreter(
        self,
        code_interpreter_identifier: str,
        *,
        x_amzn_code_interpreter_session_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersToolsInvokeRequest | CodeInterpretersToolsInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeCodeInterpreterResponse:
        """Executes code within an active code interpreter session in Amazon Bedrock AgentCore. This operation processes
        the provided code, runs it in a secure environment, and returns the execution results including output, errors,
        and generated visualizations. To execute code, you must specify the code interpreter identifier, session ID, and
        the code to run in the arguments parameter. The operation returns a stream containing the execution results,
        which can include text output, error messages, and data visualizations. This operation is subject to request
        rate limiting based on your account's service quotas. The following operations are related to
        InvokeCodeInterpreter: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session. This
                must match the identifier used when creating the session with StartCodeInterpreterSession.
            x_amzn_code_interpreter_session_id: The unique identifier of the code interpreter session to use. This must
                be an active session created with StartCodeInterpreterSession. If the session has expired or been
                stopped, the request will fail.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_code_interpreter(
                code_interpreter_identifier,
                x_amzn_code_interpreter_session_id=x_amzn_code_interpreter_session_id,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    async def invoke_data_automation(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Sync API: Invoke data automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceUnavailableException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_data_automation(x_amz_target, request_options=request_options)
        )

    async def invoke_data_automation_async(
        self,
        x_amz_target: XAmzTargetInvokeDataAutomationAsyncOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Async API: Invoke data automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_data_automation_async(x_amz_target, request_options=request_options)
        )

    async def invoke_guardrail_checks(
        self,
        *,
        body: GuardrailChecksInvokeRequest | GuardrailChecksInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeGuardrailChecksResponse:
        """Evaluates messages against inline guardrail checks. You specify the check configurations directly in the
        request, and Amazon Bedrock returns per-check results with severity or confidence scores.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ServiceUnavailableException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.invoke_guardrail_checks(body=body, request_options=request_options))

    async def invoke_model_with_bidirectional_stream(
        self,
        model_id: str,
        *,
        body: InvokeModelWithBidirectionalStreamInput | InvokeModelWithBidirectionalStreamInputDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeModelWithBidirectionalStreamResponse:
        """Invoke the specified Amazon Bedrock model to run inference using the bidirectional stream. The response is
        returned in a stream that remains open for 8 minutes. A single session can contain multiple prompts and
        responses from the model. The prompts to the model are provided as audio files and the model's responses are
        spoken back to the user and transcribed. It is possible for users to interrupt the model's response with a new
        prompt, which will halt the response speech. The model will retain contextual awareness of the conversation
        while pivoting to respond to the new prompt.

        Args:
            model_id: The model ID or ARN of the model ID to use. Currently, only amazon.nova-sonic-v1:0 is supported.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ModelErrorException; ModelStreamErrorException
                ModelNotReadyException; ThrottlingException ModelTimeoutException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ServiceUnavailableException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ModelTimeoutException | ModelErrorException | ModelNotReadyException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_model_with_bidirectional_stream(
                model_id, body=body, request_options=request_options
            ),
        )

    async def invoke_web_search(
        self,
        web_search_id: str,
        *,
        body: WebSearchInvokeRequest | WebSearchInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InvokeWebSearchOutput:
        """Searches the web and returns a ranked list of results. Each result includes a text extract from the page. You
        can filter the results by domain and by publication date. To use this operation, you must have the
        bedrock-agentcore:InvokeWebSearch permission on the resource
        arn:${Partition}:bedrock-agentcore:${Region}:aws:tool/web-search.v1.

        Args:
            web_search_id: The identifier of the web search tool to invoke. The Amazon Web Services-managed web search
                tool is web-search.v1.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreValidationException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | BedrockAgentcoreServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.invoke_web_search(web_search_id, body=body, request_options=request_options)
        )

    async def list_actors(
        self,
        memory_id: str,
        *,
        body: MemoriesActorsRequest | MemoriesActorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListActorsOutput:
        """Lists all actors in an AgentCore Memory resource. We recommend using pagination to ensure that the operation
        returns quickly and successfully. To use this operation, you must have the bedrock-agentcore:ListActors
        permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list actors.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(await self._with_raw_response.list_actors(memory_id, body=body, request_options=request_options))

    async def list_agent_runtime_versions_by_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAgentRuntimeVersionsByCapacityProviderOutput:
        """Lists the agent runtime versions that are associated with a capacity provider. Use this operation to identify
        the runtimes you must disassociate before you can delete the capacity provider. Results are paginated; use the
        nextToken parameter to retrieve additional results.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_agent_runtime_versions_by_capacity_provider(
                capacity_provider_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_automated_reasoning_policy_test_results(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAutomatedReasoningPolicyTestResultsResponse:
        """Lists test results for an Automated Reasoning policy, showing how the policy performed against various test
        scenarios and validation checks.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose test results you want to
                list.
            build_workflow_id: The unique identifier of the build workflow whose test results you want to list.
            next_token: A pagination token from a previous request to continue listing test results from where the
                previous request left off.
            max_results: The maximum number of test results to return in a single response. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException; ValidationException ThrottlingException ``error`` is
                ``ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_automated_reasoning_policy_test_results(
                policy_arn,
                build_workflow_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_data_automation_library_entities(
        self,
        library_arn: str,
        entity_type: EntityTypeOrStr,
        *,
        body: (
            DataAutomationLibrariesEntityTypeEntitiesRequest
            | DataAutomationLibrariesEntityTypeEntitiesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataAutomationLibraryEntitiesResponse:
        """Lists all stored entities in the library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            entity_type: The entity type for which the entity list is requested
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockDataAutomationValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_automation_library_entities(
                library_arn, entity_type, body=body, request_options=request_options
            ),
        )

    async def list_foundation_model_agreement_offers(
        self,
        model_id: str,
        *,
        offer_type: OfferTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFoundationModelAgreementOffersResponse:
        """Get the offers associated with the specified model.

        Args:
            model_id: Model Id of the foundation model.
            offer_type: Type of offer associated with the model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_foundation_model_agreement_offers(
                model_id, offer_type=offer_type, request_options=request_options
            ),
        )

    async def list_memory_extraction_jobs(
        self,
        memory_id: str,
        *,
        body: MemoriesExtractionJobsRequest | MemoriesExtractionJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMemoryExtractionJobsOutput:
        """Lists all long-term memory extraction jobs that are eligible to be started with optional filtering. To use
        this operation, you must have the bedrock-agentcore:ListMemoryExtractionJobs permission.

        Args:
            memory_id: The unique identifier of the memory to list extraction jobs for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_memory_extraction_jobs(
                memory_id, body=body, request_options=request_options
            ),
        )

    async def list_model_invocation_jobs(
        self,
        *,
        submit_time_after: RFC3339DateTime | None = None,
        submit_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockOperationsApiOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListModelInvocationJobsResponse:
        """Lists all batch inference jobs in the account. For more information, see View details about a batch inference
        job.

        Args:
            submit_time_after: Specify a time to filter for batch inference jobs that were submitted after the time you
                specify.
            submit_time_before: Specify a time to filter for batch inference jobs that were submitted before the time
                you specify.
            status_equals: Specify a status to filter for batch inference jobs whose statuses match the string you
                specify. The following statuses are possible: Submitted – This job has been submitted to a queue for
                validation. Validating – This job is being validated for the requirements described in Format and upload
                your batch inference data. The criteria include the following: Your IAM service role has access to the
                Amazon S3 buckets containing your files. Your files are .jsonl files and each individual record is a
                JSON object in the correct format. Note that validation doesn't check if the modelInput value matches
            name_contains: Specify a string to filter for batch inference jobs whose names contain the string.
            max_results: The maximum number of results to return. If there are more results than the number that you
                specify, a nextToken value is returned. Use the nextToken in a request to return the next batch of
                results.
            next_token: If there were more results than the value you specified in the maxResults field in a previous
                ListModelInvocationJobs request, the response would have returned a nextToken value. To see the next
                batch of results, send the nextToken value in another request.
            sort_by: An attribute by which to sort the results.
            sort_order: Specifies whether to sort the results by ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_model_invocation_jobs(
                submit_time_after=submit_time_after,
                submit_time_before=submit_time_before,
                status_equals=status_equals,
                name_contains=name_contains,
                max_results=max_results,
                next_token=next_token,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def list_payment_connectors(
        self,
        payment_manager_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPaymentConnectorsResponse:
        """Lists all payment connectors for a specified payment manager.

        Args:
            payment_manager_id: The unique identifier of the payment manager whose connectors to list.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_payment_connectors(
                payment_manager_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_policy_engine_summaries(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyEngineSummariesResponse:
        """Retrieves a paginated list of metadata-only policy engine summaries without decrypting customer content. This
        lightweight read operation returns resource identifiers, status, and timestamps for each policy engine, but does
        not include descriptions or status reasons. Because this operation does not require access to the customer's KMS
        key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            next_token: A pagination token returned from a previous ListPolicyEngineSummaries call. Use this token to
                retrieve the next page of results when the response is paginated.
            max_results: The maximum number of policy engine summaries to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | AccessDeniedException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_policy_engine_summaries(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_policy_generation_assets(
        self,
        policy_generation_id: str,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyGenerationAssetsResponse:
        """Retrieves a list of generated policy assets from a policy generation request within the AgentCore Policy
        system. This operation returns the actual Dogwood policies and related artifacts produced by the AI-powered
        policy generation process, allowing users to review and select from multiple generated policy options.

        Args:
            policy_generation_id: The unique identifier of the policy generation request whose assets are to be
                retrieved. This must be a valid generation ID from a previous StartPolicyGeneration call that has
                completed processing.
            policy_engine_id: The unique identifier of the policy engine associated with the policy generation request.
                This provides the context for the generation operation and ensures assets are retrieved from the correct
                policy engine.
            next_token: A pagination token returned from a previous ListPolicyGenerationAssets call. Use this token to
                retrieve the next page of assets when the response is paginated due to large numbers of generated policy
                options.
            max_results: The maximum number of policy generation assets to return in a single response. If not
                specified, the default is 10 assets per page, with a maximum of 100 per page. This helps control
                response size when dealing with policy generations that produce many alternative policy options.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_policy_generation_assets(
                policy_generation_id,
                policy_engine_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_policy_generation_summaries(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyGenerationSummariesResponse:
        """Retrieves a paginated list of metadata-only policy generation summaries within a policy engine without
        decrypting customer content. This lightweight read operation returns resource identifiers, status, timestamps,
        and findings for each policy generation, but does not include status reasons. Because this operation does not
        require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration
        scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy generation summaries to retrieve.
            next_token: A pagination token returned from a previous ListPolicyGenerationSummaries call. Use this token
                to retrieve the next page of results when the response is paginated.
            max_results: The maximum number of policy generation summaries to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_policy_generation_summaries(
                policy_engine_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_policy_summaries(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        target_resource_scope: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicySummariesResponse:
        """Retrieves a paginated list of metadata-only policy summaries within a policy engine without decrypting
        customer content. This lightweight read operation returns resource identifiers, status, and timestamps for each
        policy, but does not include policy definitions, descriptions, or status reasons. Because this operation does
        not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration
        scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy summaries to retrieve.
            next_token: A pagination token returned from a previous ListPolicySummaries call. Use this token to retrieve
                the next page of results when the response is paginated.
            max_results: The maximum number of policy summaries to return in a single response.
            target_resource_scope: Optional filter to list policy summaries that apply to a specific resource scope or
                resource type. This helps narrow down results to those relevant for particular Amazon Web Services
                resources, agent tools, or operational contexts within the policy engine ecosystem.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentcoreControlValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_policy_summaries(
                policy_engine_id,
                next_token=next_token,
                max_results=max_results,
                target_resource_scope=target_resource_scope,
                request_options=request_options,
            ),
        )

    async def list_tags_for_resource(
        self,
        *,
        body: (
            ListTagsForResourceRequestListTagsForResource | ListTagsForResourceRequestListTagsForResourceDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTagsForResourceResponse:
        """List the tags associated with the specified resource. For more information, see Tagging resources in the
        Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.list_tags_for_resource(body=body, request_options=request_options))

    async def list_tags_for_resource_amazon_bedrock_operations_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BedrockAgentListTagsForResourceResponse:
        """List all the tags for the resource you specify.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to list tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_amazon_bedrock_operations_api(
                resource_arn, request_options=request_options
            ),
        )

    async def list_tags_for_resource_amazon_bedrock_operations_api_post(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List tags for an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_amazon_bedrock_operations_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    async def optimize_prompt(
        self,
        *,
        body: OptimizePromptRequest | OptimizePromptRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> OptimizePromptResponse:
        """Optimizes a prompt for the task that you specify. For more information, see Optimize a prompt in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException DependencyFailedException InternalServerException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DependencyFailedException | ThrottlingException | BedrockAgentRuntimeInternalServerException |
                BadGatewayException | RawError``."""
        return unwrap(await self._with_raw_response.optimize_prompt(body=body, request_options=request_options))

    async def put_account_data_retention(
        self,
        *,
        body: DataRetentionRequest | DataRetentionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutAccountDataRetentionResponse:
        """Sets the account-wide data retention mode for Amazon Bedrock.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_account_data_retention(body=body, request_options=request_options)
        )

    async def put_use_case_for_model_access(
        self,
        *,
        body: UseCaseForModelAccessRequest | UseCaseForModelAccessRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Put usecase for model access.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_use_case_for_model_access(body=body, request_options=request_options)
        )

    async def register_marketplace_model_endpoint(
        self,
        endpoint_identifier: str,
        *,
        body: (
            MarketplaceModelEndpointsRegistrationRequest | MarketplaceModelEndpointsRegistrationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterMarketplaceModelEndpointResponse:
        """Registers an existing Amazon SageMaker endpoint with Amazon Bedrock Marketplace, allowing it to be used with
        Amazon Bedrock APIs.

        Args:
            endpoint_identifier: The ARN of the Amazon SageMaker endpoint you want to register with Amazon Bedrock
                Marketplace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ValidationException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.register_marketplace_model_endpoint(
                endpoint_identifier, body=body, request_options=request_options
            ),
        )

    async def rerank(
        self,
        *,
        body: RerankRequest | RerankRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RerankResponse:
        """Reranks the relevance of sources based on queries. For more information, see Improve the relevance of query
        responses with a reranker model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(await self._with_raw_response.rerank(body=body, request_options=request_options))

    async def retrieve(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesRetrieveRequest | KnowledgebasesRetrieveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RetrieveResponse:
        """Queries a knowledge base and retrieves information from it.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve(knowledge_base_id, body=body, request_options=request_options)
        )

    async def retrieve_and_generate(
        self,
        *,
        body: RetrieveAndGenerateRequest | RetrieveAndGenerateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RetrieveAndGenerateResponse:
        """Queries a knowledge base and generates responses based on the retrieved results and using the specified
        foundation model or inference profile. The response only cites sources that are relevant to the query. This API
        cannot be used with managed knowledge bases. Use AgenticRetrieveStream or Retrieve with managed knowledge bases.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(await self._with_raw_response.retrieve_and_generate(body=body, request_options=request_options))

    async def retrieve_and_generate_stream(
        self,
        *,
        body: RetrieveAndGenerateStreamRequest | RetrieveAndGenerateStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RetrieveAndGenerateStreamResponse:
        """Queries a knowledge base and generates responses based on the retrieved results, with output in streaming
        format. This API cannot be used with managed knowledge bases. Use AgenticRetrieveStream or Retrieve with managed
        knowledge bases. The CLI doesn't support streaming operations in Amazon Bedrock, including
        InvokeModelWithResponseStream. This operation requires permission for the bedrock:RetrieveAndGenerate action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadGatewayException ConflictException DependencyFailedException
                InternalServerException ResourceNotFoundException ServiceQuotaExceededException; ValidationException
                ThrottlingException ``error`` is ``ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | DependencyFailedException | ThrottlingException |
                BedrockAgentRuntimeInternalServerException | BadGatewayException | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_and_generate_stream(body=body, request_options=request_options)
        )

    async def retrieve_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesRetrieveRequest | MemoriesRetrieveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RetrieveMemoryRecordsOutput:
        """Searches for and retrieves memory records from an AgentCore Memory resource based on specified search
        criteria. We recommend using pagination to ensure that the operation returns quickly and successfully. To use
        this operation, you must have the bedrock-agentcore:RetrieveMemoryRecords permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to retrieve memory records.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InvalidInputException; ValidationException ResourceNotFoundException
                ServiceException ServiceQuotaExceededException ThrottledException ``error`` is ``InvalidInputException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_memory_records(memory_id, body=body, request_options=request_options)
        )

    async def rotate_payment_connector_credentials(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        body: (
            PaymentsManagersConnectorsRotateCredentialsRequest
            | PaymentsManagersConnectorsRotateCredentialsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RotatePaymentConnectorCredentialsResponse:
        """Replaces the service-managed credentials of a payment connector with newly issued credentials. Use this
        operation only for payment connectors with a provisionMode of QUICK_CREATE. For payment connectors with a
        provisionMode of MANUAL, call UpdatePaymentCredentialProvider instead after rotating credentials with the
        payment provider directly. The rotation finishes before the response is returned, and only one rotation runs at
        a time for a given payment connector. When it succeeds, the new credential is in effect and the payment
        connector stays in the READY state. When it fails, an error is returned, the payment connector and its existing
        credential are left unchanged, and you can retry the request. Rotation replaces the credential on the
        connector's credential provider, so every payment connector that uses that provider is affected. Replace any
        copy of the previous credential that you use outside AgentCore.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector whose credentials you want to rotate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.rotate_payment_connector_credentials(
                payment_manager_id, payment_connector_id, body=body, request_options=request_options
            ),
        )

    async def save_browser_session_profile(
        self,
        profile_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowserProfilesSaveRequest | BrowserProfilesSaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SaveBrowserSessionProfileResponse:
        """Saves the current state of a browser session as a reusable profile in Amazon Bedrock AgentCore. A browser
        profile captures persistent browser data such as cookies and local storage from an active session, enabling you
        to reuse this data in future browser sessions. To save a browser session profile, you must specify the profile
        identifier, browser identifier, and session ID. The session must be active when saving the profile. Once saved,
        the profile can be used with the StartBrowserSession operation to initialize new sessions with the stored
        browser state. Browser profiles are useful for scenarios that require persistent authentication, maintaining
        user preferences across sessions, or continuing tasks that depend on previously stored browser data. The
        following operations are related to SaveBrowserSessionProfile: StartBrowserSession GetBrowserSession

        Args:
            profile_identifier: The unique identifier for the browser profile. This identifier is used to reference the
                profile when starting new browser sessions. The identifier must follow the pattern of an alphanumeric
                name (up to 48 characters) followed by a hyphen and a 10-character alphanumeric suffix.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.save_browser_session_profile(
                profile_identifier,
                x_amzn_trace_id=x_amzn_trace_id,
                traceparent=traceparent,
                body=body,
                request_options=request_options,
            ),
        )

    async def search_registry_records(
        self,
        *,
        body: RegistryRecordsSearchRequest | RegistryRecordsSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchRegistryRecordsResponse:
        """Searches for registry records using semantic, lexical, or hybrid queries. Returns metadata for matching
        records ordered by relevance within the specified registry.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.search_registry_records(body=body, request_options=request_options))

    async def start_automated_reasoning_policy_build_workflow(
        self,
        policy_arn: str,
        build_workflow_type: BuildWorkflowTypeAmazonBedrockOperationsApiOrStr,
        *,
        x_amz_client_token: str | None = None,
        body: (
            AutomatedReasoningPolicyBuildWorkflowSource | AutomatedReasoningPolicyBuildWorkflowSourceDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAutomatedReasoningPolicyBuildWorkflowResponse:
        """Starts a new build workflow for an Automated Reasoning policy. This initiates the process of analyzing source
        documents and generating policy rules, variables, and types.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to start the build
                workflow.
            build_workflow_type: The type of build workflow to start (e.g., DOCUMENT_INGESTION for processing new
                documents, POLICY_REPAIR for fixing existing policies).
            x_amz_client_token: A unique, case-sensitive identifier to ensure that the operation completes no more than
                once. If this token matches a previous request, Amazon Bedrock ignores the request but doesn't return an
                error.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ResourceInUseException; ServiceQuotaExceededException;
                ValidationException InternalServerException ResourceNotFoundException ThrottlingException ``error`` is
                ``ConflictException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_automated_reasoning_policy_build_workflow(
                policy_arn,
                build_workflow_type,
                x_amz_client_token=x_amz_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def start_automated_reasoning_policy_test_workflow(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest
            | AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAutomatedReasoningPolicyTestWorkflowResponse:
        """Initiates a test workflow to validate Automated Reasoning policy tests. The workflow executes the specified
        tests against the policy and generates validation results.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to test.
            build_workflow_id: The build workflow identifier. The build workflow must show a COMPLETED status before
                running tests.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceInUseException; ValidationException
                ResourceNotFoundException ThrottlingException ``error`` is ``ResourceInUseException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_automated_reasoning_policy_test_workflow(
                policy_arn, build_workflow_id, body=body, request_options=request_options
            ),
        )

    async def start_memory_extraction_job(
        self,
        memory_id: str,
        *,
        body: MemoriesExtractionJobsStartRequest | MemoriesExtractionJobsStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartMemoryExtractionJobOutput:
        """Starts a memory extraction job that processes events that failed extraction previously in an AgentCore Memory
        resource and produces structured memory records. When earlier extraction attempts have left events unprocessed,
        this job will pick up and extract those as well. To use this operation, you must have the
        bedrock-agentcore:StartMemoryExtractionJob permission.

        Args:
            memory_id: The unique identifier of the memory for which to start extraction jobs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceException ServiceQuotaExceededException
                ThrottledException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottledException |
                ServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_memory_extraction_job(
                memory_id, body=body, request_options=request_options
            ),
        )

    async def stop_runtime_session(
        self,
        agent_runtime_arn: str,
        x_amzn_bedrock_agent_core_runtime_session_id: str,
        *,
        qualifier: str | None = None,
        body: RuntimesStopruntimesessionRequest | RuntimesStopruntimesessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StopRuntimeSessionResponse:
        """Stops a session that is running in an running AgentCore Runtime agent.

        Args:
            agent_runtime_arn: The ARN of the agent that contains the session that you want to stop.
            x_amzn_bedrock_agent_core_runtime_session_id: The ID of the session that you want to stop.
            qualifier: Optional qualifier to specify an agent alias, such as prodcode&gt; or dev. If you don't provide a
                value, the DEFAULT alias is used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; RetryableConflictException InternalServerException
                ResourceNotFoundException RuntimeClientError ServiceQuotaExceededException ThrottlingException
                UnauthorizedException ValidationException ``error`` is ``BedrockAgentcoreValidationException |
                UnauthorizedException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | RuntimeClientError | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_runtime_session(
                agent_runtime_arn,
                x_amzn_bedrock_agent_core_runtime_session_id,
                qualifier=qualifier,
                body=body,
                request_options=request_options,
            ),
        )

    async def submit_registry_record_for_approval(
        self, registry_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SubmitRegistryRecordForApprovalResponse:
        """Submits a registry record for approval. This transitions the record from DRAFT status to PENDING_APPROVAL
        status. If the registry has auto-approval enabled, the record is automatically approved.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to submit for approval. You can specify either the Amazon
                Resource Name (ARN) or the ID of the record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.submit_registry_record_for_approval(
                registry_id, record_id, request_options=request_options
            ),
        )

    async def synchronize_gateway_targets(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysSynchronizeTargetsRequest | GatewaysSynchronizeTargetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SynchronizeGatewayTargetsResponse:
        """Synchronizes the gateway targets by fetching the latest tool definitions from the target endpoints. You
        cannot synchronize a target that is in a pending authorization state (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH,
        or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete or fail before synchronizing. You cannot
        synchronize a target that has a static tool schema (mcpToolSchema) configured. Remove the static schema through
        an UpdateGatewayTarget call to enable dynamic tool synchronization.

        Args:
            gateway_identifier: The gateway Identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.synchronize_gateway_targets(
                gateway_identifier, body=body, request_options=request_options
            ),
        )

    async def tag_resource(
        self,
        *,
        body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate tags with a resource. For more information, see Tagging resources in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                TooManyTagsException; ValidationException ``error`` is ``TooManyTagsException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(body=body, request_options=request_options))

    async def tag_resource_amazon_bedrock_operations_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate tags with a resource. For more information, see Tagging resources in the Amazon Bedrock User Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is
                ``BedrockAgentValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_amazon_bedrock_operations_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    async def tag_resource_amazon_bedrock_operations_api_variant_dygmkn(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Tag an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_amazon_bedrock_operations_api_variant_dygmkn(
                x_amz_target, request_options=request_options
            ),
        )

    async def untag_resource(
        self,
        *,
        body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove one or more tags from a resource. For more information, see Tagging resources in the Amazon Bedrock
        User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(body=body, request_options=request_options))

    async def untag_resource_amazon_bedrock_operations_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Remove tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource from which to remove tags.
            tag_keys: A list of keys of the tags to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``BedrockAgentValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_amazon_bedrock_operations_api(
                resource_arn, tag_keys, request_options=request_options
            ),
        )

    async def untag_resource_amazon_bedrock_operations_api_post(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Untag an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_amazon_bedrock_operations_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_automated_reasoning_policy_annotations(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest
            | AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateAutomatedReasoningPolicyAnnotationsResponse:
        """Updates the annotations for an Automated Reasoning policy build workflow. This allows you to modify extracted
        rules, variables, and types before finalizing the policy.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to
                update.
            build_workflow_id: The unique identifier of the build workflow whose annotations you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``ConflictException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_automated_reasoning_policy_annotations(
                policy_arn, build_workflow_id, body=body, request_options=request_options
            ),
        )

    async def update_memory(
        self,
        memory_id: str,
        *,
        body: MemoriesUpdateRequest | MemoriesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateMemoryOutput:
        """Update an Amazon Bedrock AgentCore Memory resource memory.

        Args:
            memory_id: The unique identifier of the memory to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException ResourceNotFoundException ServiceException
                ServiceQuotaExceededException ThrottledException ValidationException ``error`` is
                ``BedrockAgentcoreControlValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | BedrockAgentcoreControlThrottledException |
                BedrockAgentcoreControlServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_memory(memory_id, body=body, request_options=request_options)
        )

    async def update_registry_record_status(
        self,
        registry_id: str,
        record_id: str,
        *,
        body: RegistriesRecordsStatusRequest | RegistriesRecordsStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRegistryRecordStatusResponse:
        """Updates the status of a registry record. Use this operation to approve, reject, or deprecate a registry
        record.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to update the status for. You can specify either the Amazon
                Resource Name (ARN) or the ID of the record.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``BedrockAgentcoreControlValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_registry_record_status(
                registry_id, record_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def agentic_retrieve_stream(
        self,
        *,
        body: AgenticRetrieveStreamRequest | AgenticRetrieveStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AgenticRetrieveStreamResponse, AgenticRetrieveStreamErrorBody]:
        """Retrieves information from one or more knowledge bases using an agentic approach. Agentic retrieval uses a
        foundation model to intelligently decompose complex queries into sub-queries and iteratively retrieve relevant
        information from your knowledge bases. This approach improves retrieval accuracy for complex, multi-step
        questions that a single retrieval pass might not fully address. The operation returns results through a stream
        that includes retrieval results, trace events for visibility into the process, and a generated response
        synthesized from the results by default, which can be turned off.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/agenticRetrieveStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgenticRetrieveStreamRequest | AgenticRetrieveStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AgenticRetrieveStreamResponse],
            error_mapper=agentic_retrieve_stream_error_mapper,
            request_options=request_options,
        )

    def apply_guardrail(
        self,
        guardrail_identifier: str,
        guardrail_version: str,
        *,
        body: GuardrailVersionApplyRequest | GuardrailVersionApplyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApplyGuardrailResponse, ApplyGuardrailErrorBody]:
        """The action to apply a guardrail. For troubleshooting some of the common errors you might encounter when using
        the ApplyGuardrail API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon Bedrock User Guide

        Args:
            guardrail_identifier: The guardrail identifier used in the request to apply the guardrail.
            guardrail_version: The guardrail version used in the request to apply the guardrail.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api(
                "/guardrail/{guardrailIdentifier}/version/{guardrailVersion}/apply"
            ),
            path_params=[
                param[str]("guardrailIdentifier", guardrail_identifier),
                param[str]("guardrailVersion", guardrail_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailVersionApplyRequest | GuardrailVersionApplyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApplyGuardrailResponse],
            error_mapper=apply_guardrail_error_mapper,
            request_options=request_options,
        )

    def cancel_automated_reasoning_policy_build_workflow(
        self, policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelAutomatedReasoningPolicyBuildWorkflowErrorBody]:
        """Cancels a running Automated Reasoning policy build workflow. This stops the policy generation process and
        prevents further processing of the source documents.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to cancel.
            build_workflow_id: The unique identifier of the build workflow to cancel. You can get this ID from the
                StartAutomatedReasoningPolicyBuildWorkflow response or by listing build workflows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/cancel"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_automated_reasoning_policy_build_workflow_error_mapper,
            request_options=request_options,
        )

    def check_ingested_document_acl(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest
            | KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckIngestedDocumentAclResponse, CheckIngestedDocumentAclErrorBody]:
        """Checks whether a user has access to a specific document by verifying against the ingested access control list
        (ACL) in a knowledge base. Use this operation to validate that document-level access control is working as
        expected after ingestion. To use this operation, you must have the bedrock:CheckIngestedDocumentAcl permission.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/check-ingested-document-acl"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest
                    | KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CheckIngestedDocumentAclResponse],
            error_mapper=check_ingested_document_acl_error_mapper,
            request_options=request_options,
        )

    def copy_blueprint_stage(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsCopyStageRequest | BlueprintsCopyStageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CopyBlueprintStageErrorBody]:
        """Copies a Blueprint from one stage to another

        Args:
            blueprint_arn: Blueprint to be copied
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/copy-stage"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsCopyStageRequest | BlueprintsCopyStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=copy_blueprint_stage_error_mapper,
            request_options=request_options,
        )

    def count_tokens(
        self,
        model_id: str,
        *,
        body: ModelCountTokensRequest | ModelCountTokensRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CountTokensResponse, CountTokensErrorBody]:
        """Returns the token count for a given inference request. This operation helps you estimate token usage before
        sending requests to foundation models by returning the token count that would be used if the same input were
        sent to the model in an inference request. Token counting is model-specific because different models use
        different tokenization strategies. The token count returned by this operation will match the token count that
        would be charged if the same input were sent to the model in an InvokeModel or Converse request. You can use
        this operation to: Estimate costs before sending inference requests. Optimize prompts to fit within token
        limits. Plan for token usage in your applications. This operation accepts the same input formats as InvokeModel
        and Converse, allowing you to count tokens for both raw text inputs and structured conversation formats. The
        following operations are related to CountTokens: InvokeModel - Sends inference requests to foundation models
        Converse - Sends conversation-based inference requests to foundation models

        Args:
            model_id: The unique identifier or ARN of the foundation model to use for token counting. Each model
                processes tokens differently, so the token count is specific to the model you specify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/model/{modelId}/count-tokens"),
            path_params=[param[str]("modelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelCountTokensRequest | ModelCountTokensRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CountTokensResponse],
            error_mapper=count_tokens_error_mapper,
            request_options=request_options,
        )

    def create_automated_reasoning_policy_version(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAutomatedReasoningPolicyVersionResponse, CreateAutomatedReasoningPolicyVersionErrorBody]:
        """Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy
        rules while maintaining previous versions for rollback or comparison purposes.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/versions"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateAutomatedReasoningPolicyVersionResponse],
            error_mapper=create_automated_reasoning_policy_version_error_mapper,
            request_options=request_options,
        )

    def create_foundation_model_agreement(
        self,
        *,
        body: CreateFoundationModelAgreementRequest | CreateFoundationModelAgreementRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFoundationModelAgreementResponse, CreateFoundationModelAgreementErrorBody]:
        """Request a model access agreement for the specified model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/create-foundation-model-agreement"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateFoundationModelAgreementRequest | CreateFoundationModelAgreementRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFoundationModelAgreementResponse],
            error_mapper=create_foundation_model_agreement_error_mapper,
            request_options=request_options,
        )

    def create_model_invocation_job(
        self,
        *,
        body: ModelInvocationJobRequest | ModelInvocationJobRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelInvocationJobResponse, CreateModelInvocationJobErrorBody]:
        """Creates a batch inference job to invoke a model on multiple prompts. Format your data according to Format
        your inference data and upload it to an Amazon S3 bucket. For more information, see Process multiple prompts
        with batch inference. The response returns a jobArn that you can use to stop or get details about the job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-invocation-job"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelInvocationJobRequest | ModelInvocationJobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateModelInvocationJobResponse],
            error_mapper=create_model_invocation_job_error_mapper,
            request_options=request_options,
        )

    def delete_foundation_model_agreement(
        self,
        *,
        body: DeleteFoundationModelAgreementRequest | DeleteFoundationModelAgreementRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteFoundationModelAgreementErrorBody]:
        """Delete the model access agreement for the specified model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/delete-foundation-model-agreement"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteFoundationModelAgreementRequest | DeleteFoundationModelAgreementRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_foundation_model_agreement_error_mapper,
            request_options=request_options,
        )

    def delete_memory(
        self, memory_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteMemoryOutput, DeleteMemoryErrorBody]:
        """Deletes an Amazon Bedrock AgentCore Memory resource. When you delete a memory resource, it is permanently
        removed.

        Args:
            memory_id: The unique identifier of the memory to delete.
            client_token: A client token is used for keeping track of idempotent requests. It can contain a session id
                which can be around 250 chars, combined with a unique Amazon Web Services identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/{memoryId}/delete"),
            path_params=[param[str]("memoryId", memory_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteMemoryOutput],
            error_mapper=delete_memory_error_mapper,
            request_options=request_options,
        )

    def deregister_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeregisterMarketplaceModelEndpointErrorBody]:
        """Deregisters an endpoint for a model from Amazon Bedrock Marketplace. This operation removes the endpoint's
        association with Amazon Bedrock but does not delete the underlying Amazon SageMaker endpoint.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to deregister.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointArn}/registration"
            ),
            path_params=[param[str]("endpointArn", endpoint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=deregister_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    def export_automated_reasoning_policy_version(
        self, policy_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ExportAutomatedReasoningPolicyVersionResponse, ExportAutomatedReasoningPolicyVersionErrorBody]:
        """Exports the policy definition for an Automated Reasoning policy version. Returns the complete policy
        definition including rules, variables, and custom variable types in a structured format.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to export. Can be either the
                unversioned ARN for the draft policy or a versioned ARN for a specific policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/export"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ExportAutomatedReasoningPolicyVersionResponse],
            error_mapper=export_automated_reasoning_policy_version_error_mapper,
            request_options=request_options,
        )

    def generate_query(
        self,
        *,
        body: GenerateQueryRequest | GenerateQueryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerateQueryResponse, GenerateQueryErrorBody]:
        """Generates an SQL query from a natural language query. For more information, see Generate a query for
        structured data in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/generateQuery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GenerateQueryRequest | GenerateQueryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GenerateQueryResponse],
            error_mapper=generate_query_error_mapper,
            request_options=request_options,
        )

    def get_account_data_retention(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAccountDataRetentionResponse, GetAccountDataRetentionErrorBody]:
        """Returns the account-wide data retention mode for Amazon Bedrock.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/data-retention"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAccountDataRetentionResponse],
            error_mapper=get_account_data_retention_error_mapper,
            request_options=request_options,
        )

    def get_automated_reasoning_policy_annotations(
        self, policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyAnnotationsResponse, GetAutomatedReasoningPolicyAnnotationsErrorBody]:
        """Retrieves the current annotations for an Automated Reasoning policy build workflow. Annotations contain
        corrections to the rules, variables and types to be applied to the policy.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to
                retrieve.
            build_workflow_id: The unique identifier of the build workflow whose annotations you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/annotations"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutomatedReasoningPolicyAnnotationsResponse],
            error_mapper=get_automated_reasoning_policy_annotations_error_mapper,
            request_options=request_options,
        )

    def get_automated_reasoning_policy_build_workflow_result_assets(
        self,
        policy_arn: str,
        build_workflow_id: str,
        asset_type: AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr,
        *,
        asset_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse,
        GetAutomatedReasoningPolicyBuildWorkflowResultAssetsErrorBody,
    ]:
        """Retrieves the resulting assets from a completed Automated Reasoning policy build workflow, including build
        logs, quality reports, and generated policy artifacts.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow assets you
                want to retrieve.
            build_workflow_id: The unique identifier of the build workflow whose result assets you want to retrieve.
            asset_type: The type of asset to retrieve (e.g., BUILD_LOG, QUALITY_REPORT, POLICY_DEFINITION,
                GENERATED_TEST_CASES, POLICY_SCENARIOS, FIDELITY_REPORT, ASSET_MANIFEST, SOURCE_DOCUMENT).
            asset_id: The unique identifier of the specific asset to retrieve when multiple assets of the same type
                exist. This is required when retrieving SOURCE_DOCUMENT assets, as multiple source documents may have
                been used in the workflow. The asset ID can be obtained from the asset manifest.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/result-assets"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            query_params=[
                param[AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr]("assetType", asset_type),
                param[str | None]("assetId", asset_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse],
            error_mapper=get_automated_reasoning_policy_build_workflow_result_assets_error_mapper,
            request_options=request_options,
        )

    def get_automated_reasoning_policy_next_scenario(
        self, policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyNextScenarioResponse, GetAutomatedReasoningPolicyNextScenarioErrorBody]:
        """Retrieves the next test scenario for validating an Automated Reasoning policy. This is used during the
        interactive policy refinement process to test policy behavior.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which you want to get the
                next test scenario.
            build_workflow_id: The unique identifier of the build workflow associated with the test scenarios.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/scenarios"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutomatedReasoningPolicyNextScenarioResponse],
            error_mapper=get_automated_reasoning_policy_next_scenario_error_mapper,
            request_options=request_options,
        )

    def get_automated_reasoning_policy_test_result(
        self,
        policy_arn: str,
        build_workflow_id: str,
        test_case_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAutomatedReasoningPolicyTestResultResponse, GetAutomatedReasoningPolicyTestResultErrorBody]:
        """Retrieves the test result for a specific Automated Reasoning policy test. Returns detailed validation
        findings and execution status.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy.
            build_workflow_id: The build workflow identifier. The build workflow must display a COMPLETED status to get
                results.
            test_case_id: The unique identifier of the test for which to retrieve results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-cases/{testCaseId}/test-results",
            ),
            path_params=[
                param[str]("policyArn", policy_arn),
                param[str]("buildWorkflowId", build_workflow_id),
                param[str]("testCaseId", test_case_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAutomatedReasoningPolicyTestResultResponse],
            error_mapper=get_automated_reasoning_policy_test_result_error_mapper,
            request_options=request_options,
        )

    def get_blueprint_optimization_status(
        self, invocation_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBlueprintOptimizationStatusResponse, GetBlueprintOptimizationStatusErrorBody]:
        """API used to get blueprint optimization status.

        Args:
            invocation_arn: Invocation arn.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/getBlueprintOptimizationStatus/{invocationArn}"
            ),
            path_params=[param[str]("invocationArn", invocation_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBlueprintOptimizationStatusResponse],
            error_mapper=get_blueprint_optimization_status_error_mapper,
            request_options=request_options,
        )

    def get_data_automation_library_entity(
        self,
        library_arn: str,
        entity_type: EntityTypeOrStr,
        entity_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDataAutomationLibraryEntityResponse, GetDataAutomationLibraryEntityErrorBody]:
        """Gets an existing entity based on entity type from the library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            entity_type: The entity type for which the entity is requested
            entity_id: Unique identifier for the entity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/entityType/{entityType}/entities/{entityId}"
            ),
            path_params=[
                param[str]("libraryArn", library_arn),
                param[EntityTypeOrStr]("entityType", entity_type),
                param[str]("entityId", entity_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataAutomationLibraryEntityResponse],
            error_mapper=get_data_automation_library_entity_error_mapper,
            request_options=request_options,
        )

    def get_data_automation_status(
        self,
        x_amz_target: XAmzTargetGetDataAutomationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDataAutomationStatusErrorBody]:
        """API used to get data automation status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#GetDataAutomationStatus"),
            headers=[
                param[XAmzTargetGetDataAutomationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_data_automation_status_error_mapper,
            request_options=request_options,
        )

    def get_document_content(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        document_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest
            | KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDocumentContentResponse, GetDocumentContentErrorBody]:
        """Retrieves the content of an ingested document from a knowledge base, or of an image embedded in the document.
        Returns a pre-signed URL for downloading the content. Use this operation to display the source of a Retrieve
        result.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            document_id: The unique identifier of the document to retrieve content for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/{documentId}/content"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("dataSourceId", data_source_id),
                param[str]("documentId", document_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest
                    | KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDocumentContentResponse],
            error_mapper=get_document_content_error_mapper,
            request_options=request_options,
        )

    def get_execution_flow_snapshot(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetExecutionFlowSnapshotResponse, GetExecutionFlowSnapshotErrorBody]:
        """Retrieves the flow definition snapshot used for a flow execution. The snapshot represents the flow metadata
        and definition as it existed at the time the execution was started. Note that even if the flow is edited after
        an execution starts, the snapshot connected to the execution remains unchanged. Flow executions is in preview
        release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the flow execution.
            execution_identifier: The unique identifier of the flow execution.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/flowsnapshot"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
                param[str]("executionIdentifier", execution_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetExecutionFlowSnapshotResponse],
            error_mapper=get_execution_flow_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_foundation_model_availability(
        self, model_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFoundationModelAvailabilityResponse, GetFoundationModelAvailabilityErrorBody]:
        """Get information about the Foundation model availability.

        Args:
            model_id: The model Id of the foundation model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/foundation-model-availability/{modelId}"
            ),
            path_params=[param[str]("modelId", model_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFoundationModelAvailabilityResponse],
            error_mapper=get_foundation_model_availability_error_mapper,
            request_options=request_options,
        )

    def get_ingested_document_acl(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesGetIngestedDocumentAclRequest
            | KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIngestedDocumentAclResponse, GetIngestedDocumentAclErrorBody]:
        """Retrieves the ingested access control list (ACL) for a specific document in a knowledge base. Use this
        operation to inspect the allow and deny lists that were ingested for a document to troubleshoot access control
        issues. To use this operation, you must have the bedrock:GetIngestedDocumentAcl permission.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/get-ingested-document-acl"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesGetIngestedDocumentAclRequest
                    | KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIngestedDocumentAclResponse],
            error_mapper=get_ingested_document_acl_error_mapper,
            request_options=request_options,
        )

    def get_memory(
        self, memory_id: str, *, view: ViewOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMemoryOutput, GetMemoryErrorBody]:
        """Retrieve an existing Amazon Bedrock AgentCore Memory resource.

        Args:
            memory_id: The unique identifier of the memory to retrieve.
            view: The level of detail to return for the memory.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/{memoryId}/details"),
            path_params=[param[str]("memoryId", memory_id)],
            query_params=[param[ViewOrStr | None]("view", view)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMemoryOutput],
            error_mapper=get_memory_error_mapper,
            request_options=request_options,
        )

    def get_memory_record2(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemoryRecordOutput, GetMemoryRecord2ErrorBody]:
        """Retrieves a specific memory record from an AgentCore Memory resource. To use this operation, you must have
        the bedrock-agentcore:GetMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the memory record.
            memory_record_id: The identifier of the memory record to retrieve.
            namespace: The namespace of the memory record to retrieve. This value is used for IAM condition key
                authorization.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memories/{memoryId}/memoryRecord/{memoryRecordId}"),
            path_params=[param[str]("memoryId", memory_id), param[str]("memoryRecordId", memory_record_id)],
            query_params=[param[str | None]("namespace", namespace)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMemoryRecordOutput],
            error_mapper=get_memory_record2_error_mapper,
            request_options=request_options,
        )

    def get_model_invocation_job(
        self, job_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelInvocationJobResponse, GetModelInvocationJobErrorBody]:
        """Gets details about a batch inference job. For more information, see Monitor batch inference jobs

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the batch inference job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-invocation-job/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetModelInvocationJobResponse],
            error_mapper=get_model_invocation_job_error_mapper,
            request_options=request_options,
        )

    def get_policy_engine_summary(
        self, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyEngineSummaryResponse, GetPolicyEngineSummaryErrorBody]:
        """Retrieves a metadata-only summary of a specific policy engine without decrypting customer content. This
        lightweight read operation returns resource identifiers, status, timestamps, and the encryption key ARN, but
        does not include the description or status reasons. Because this operation does not require access to the
        customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only
        metadata is needed.

        Args:
            policy_engine_id: The unique identifier of the policy engine to retrieve the summary for. This must be a
                valid policy engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engine-summaries/{policyEngineId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyEngineSummaryResponse],
            error_mapper=get_policy_engine_summary_error_mapper,
            request_options=request_options,
        )

    def get_policy_generation_summary(
        self, policy_generation_id: str, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyGenerationSummaryResponse, GetPolicyGenerationSummaryErrorBody]:
        """Retrieves a metadata-only summary of a specific policy generation request without decrypting customer
        content. This lightweight read operation returns resource identifiers, status, timestamps, and findings, but
        does not include status reasons. Because this operation does not require access to the customer's KMS key, it is
        suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            policy_generation_id: The unique identifier of the policy generation request to retrieve the summary for.
            policy_engine_id: The identifier of the policy engine associated with the policy generation request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generation-summaries/{policyGenerationId}"
            ),
            path_params=[
                param[str]("policyGenerationId", policy_generation_id),
                param[str]("policyEngineId", policy_engine_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicyGenerationSummaryResponse],
            error_mapper=get_policy_generation_summary_error_mapper,
            request_options=request_options,
        )

    def get_policy_summary(
        self, policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicySummaryResponse, GetPolicySummaryErrorBody]:
        """Retrieves a metadata-only summary of a specific policy without decrypting customer content. This lightweight
        read operation returns resource identifiers, status, and timestamps, but does not include the policy definition,
        description, or status reasons. Because this operation does not require access to the customer's KMS key, it is
        suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to retrieve the summary for.
            policy_id: The unique identifier of the policy to retrieve the summary for. This must be a valid policy ID
                that exists within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-summaries/{policyId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id), param[str]("policyId", policy_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPolicySummaryResponse],
            error_mapper=get_policy_summary_error_mapper,
            request_options=request_options,
        )

    def get_use_case_for_model_access(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetUseCaseForModelAccessResponse, GetUseCaseForModelAccessErrorBody]:
        """Get usecase for model access.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/use-case-for-model-access"
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUseCaseForModelAccessResponse],
            error_mapper=get_use_case_for_model_access_error_mapper,
            request_options=request_options,
        )

    def ingest_data(
        self,
        memory_id: str,
        *,
        body: MemoriesIngestRequest | MemoriesIngestRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IngestDataOutput, IngestDataErrorBody]:
        """Submits content directly for ingestion to generate long-term memory records in a AgentCore Memory resource.
        To use this operation, you must have the bedrock-agentcore:IngestData permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource to ingest content into.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/ingest"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesIngestRequest | MemoriesIngestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[IngestDataOutput],
            error_mapper=ingest_data_error_mapper,
            request_options=request_options,
        )

    def invoke_agent(
        self,
        agent_id: str,
        agent_alias_id: str,
        session_id: str,
        *,
        x_amz_source_arn: str | None = None,
        body: (
            AgentsAgentAliasesSessionsSessionIdTextRequest | AgentsAgentAliasesSessionsSessionIdTextRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeAgentResponse, InvokeAgentErrorBody]:
        """Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For
        capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can
        continue to use the service as normal. For more information, see Amazon Bedrock Agents Classic availability
        change. Sends a prompt for the agent to process and respond to. Note the following fields for the request: To
        continue the same conversation with an agent, use the same sessionId value in the request. To activate trace
        enablement, turn enableTrace to true. Trace enablement helps you follow the agent's reasoning process that led
        it to the information it processed, the actions it took, and the final result it yielded. For more information,
        see Trace enablement. End a conversation by setting endSession to true. In the sessionState object, you can
        include attributes for the session or prompt or, if you configured an action group to return control, results
        from invocation of the action group. The response contains both chunk and trace attributes. The final response
        is returned in the bytes field of the chunk object. The InvokeAgent returns one chunk for the entire
        interaction. The

        Args:
            agent_id: The unique identifier of the agent to use.
            agent_alias_id: The alias of the agent to use.
            session_id: The unique identifier of the session. Use the same value across requests to continue the same
                conversation.
            x_amz_source_arn: The ARN of the resource making the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/agents/{agentId}/agentAliases/{agentAliasId}/sessions/{sessionId}/text"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentAliasId", agent_alias_id),
                param[str]("sessionId", session_id),
            ],
            headers=[param[str | None]("x-amz-source-arn", x_amz_source_arn), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentAliasesSessionsSessionIdTextRequest
                    | AgentsAgentAliasesSessionsSessionIdTextRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeAgentResponse],
            error_mapper=invoke_agent_error_mapper,
            request_options=request_options,
        )

    def invoke_agent_runtime_command(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        account_id: str | None = None,
        accept: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        body: InvokeAgentRuntimeCommandRequestBody | InvokeAgentRuntimeCommandRequestBodyDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeAgentRuntimeCommandResponse, InvokeAgentRuntimeCommandErrorBody]:
        """Executes a command in a runtime session container and streams the output back to the caller. This operation
        allows you to run shell commands within the agent runtime environment and receive real-time streaming responses
        including standard output and standard error. To invoke a command, you must specify the agent runtime ARN and a
        runtime session ID. The command execution supports streaming responses, allowing you to receive output as it
        becomes available through contentStart, contentDelta, and contentStop events. To use this operation, you must
        have the bedrock-agentcore:InvokeAgentRuntimeCommand permission.

        Args:
            agent_runtime_arn: The Amazon Resource Name (ARN) of the agent runtime on which to execute the command. This
                identifies the specific agent runtime environment where the command will run.
            qualifier: The qualifier to use for the agent runtime. This is an endpoint name that points to a specific
                version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime.
            account_id: The identifier of the Amazon Web Services account for the agent runtime resource. This parameter
                is required when you specify an agent ID instead of the full ARN for agentRuntimeArn.
            accept: The desired MIME type for the response from the agent runtime command. This tells the agent runtime
                what format to use for the response data. Common values include application/json for JSON data.
            x_amzn_bedrock_agent_core_runtime_session_id: The unique identifier of the runtime session in which to
                execute the command. This session ID is used to maintain state and context across multiple command
                invocations.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            tracestate: The trace state information for distributed tracing.
            baggage: Additional context information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runtimes/{agentRuntimeArn}/commands"),
            path_params=[param[str]("agentRuntimeArn", agent_runtime_arn)],
            query_params=[param[str | None]("qualifier", qualifier), param[str | None]("accountId", account_id)],
            headers=[
                param[str | None]("Accept", accept),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id
                ),
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[str | None]("tracestate", tracestate),
                param[str | None]("baggage", baggage),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[InvokeAgentRuntimeCommandRequestBody | InvokeAgentRuntimeCommandRequestBodyDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeAgentRuntimeCommandResponse],
            error_mapper=invoke_agent_runtime_command_error_mapper,
            request_options=request_options,
        )

    def invoke_blueprint_optimization_async(
        self,
        *,
        body: InvokeBlueprintOptimizationAsyncRequest | InvokeBlueprintOptimizationAsyncRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeBlueprintOptimizationAsyncResponse, InvokeBlueprintOptimizationAsyncErrorBody]:
        """Invoke an async job to perform Blueprint Optimization

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/invokeBlueprintOptimizationAsync"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvokeBlueprintOptimizationAsyncRequest | InvokeBlueprintOptimizationAsyncRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeBlueprintOptimizationAsyncResponse],
            error_mapper=invoke_blueprint_optimization_async_error_mapper,
            request_options=request_options,
        )

    def invoke_code_interpreter(
        self,
        code_interpreter_identifier: str,
        *,
        x_amzn_code_interpreter_session_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersToolsInvokeRequest | CodeInterpretersToolsInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeCodeInterpreterResponse, InvokeCodeInterpreterErrorBody]:
        """Executes code within an active code interpreter session in Amazon Bedrock AgentCore. This operation processes
        the provided code, runs it in a secure environment, and returns the execution results including output, errors,
        and generated visualizations. To execute code, you must specify the code interpreter identifier, session ID, and
        the code to run in the arguments parameter. The operation returns a stream containing the execution results,
        which can include text output, error messages, and data visualizations. This operation is subject to request
        rate limiting based on your account's service quotas. The following operations are related to
        InvokeCodeInterpreter: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session. This
                must match the identifier used when creating the session with StartCodeInterpreterSession.
            x_amzn_code_interpreter_session_id: The unique identifier of the code interpreter session to use. This must
                be an active session created with StartCodeInterpreterSession. If the session has expired or been
                stopped, the request will fail.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/tools/invoke"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            headers=[
                param[str | None]("x-amzn-code-interpreter-session-id", x_amzn_code_interpreter_session_id),
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CodeInterpretersToolsInvokeRequest | CodeInterpretersToolsInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeCodeInterpreterResponse],
            error_mapper=invoke_code_interpreter_error_mapper,
            request_options=request_options,
        )

    def invoke_data_automation(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, InvokeDataAutomationErrorBody]:
        """Sync API: Invoke data automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#InvokeDataAutomation"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=invoke_data_automation_error_mapper,
            request_options=request_options,
        )

    def invoke_data_automation_async(
        self,
        x_amz_target: XAmzTargetInvokeDataAutomationAsyncOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, InvokeDataAutomationAsyncErrorBody]:
        """Async API: Invoke data automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#InvokeDataAutomationAsync"),
            headers=[
                param[XAmzTargetInvokeDataAutomationAsyncOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=invoke_data_automation_async_error_mapper,
            request_options=request_options,
        )

    def invoke_guardrail_checks(
        self,
        *,
        body: GuardrailChecksInvokeRequest | GuardrailChecksInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeGuardrailChecksResponse, InvokeGuardrailChecksErrorBody]:
        """Evaluates messages against inline guardrail checks. You specify the check configurations directly in the
        request, and Amazon Bedrock returns per-check results with severity or confidence scores.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/guardrail-checks/invoke"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailChecksInvokeRequest | GuardrailChecksInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeGuardrailChecksResponse],
            error_mapper=invoke_guardrail_checks_error_mapper,
            request_options=request_options,
        )

    def invoke_model_with_bidirectional_stream(
        self,
        model_id: str,
        *,
        body: InvokeModelWithBidirectionalStreamInput | InvokeModelWithBidirectionalStreamInputDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeModelWithBidirectionalStreamResponse, InvokeModelWithBidirectionalStreamErrorBody]:
        """Invoke the specified Amazon Bedrock model to run inference using the bidirectional stream. The response is
        returned in a stream that remains open for 8 minutes. A single session can contain multiple prompts and
        responses from the model. The prompts to the model are provided as audio files and the model's responses are
        spoken back to the user and transcribed. It is possible for users to interrupt the model's response with a new
        prompt, which will halt the response speech. The model will retain contextual awareness of the conversation
        while pivoting to respond to the new prompt.

        Args:
            model_id: The model ID or ARN of the model ID to use. Currently, only amazon.nova-sonic-v1:0 is supported.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api(
                "/model/{modelId}/invoke-with-bidirectional-stream"
            ),
            path_params=[param[str]("modelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvokeModelWithBidirectionalStreamInput | InvokeModelWithBidirectionalStreamInputDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeModelWithBidirectionalStreamResponse],
            error_mapper=invoke_model_with_bidirectional_stream_error_mapper,
            request_options=request_options,
        )

    def invoke_web_search(
        self,
        web_search_id: str,
        *,
        body: WebSearchInvokeRequest | WebSearchInvokeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeWebSearchOutput, InvokeWebSearchErrorBody]:
        """Searches the web and returns a ranked list of results. Each result includes a text extract from the page. You
        can filter the results by domain and by publication date. To use this operation, you must have the
        bedrock-agentcore:InvokeWebSearch permission on the resource
        arn:${Partition}:bedrock-agentcore:${Region}:aws:tool/web-search.v1.

        Args:
            web_search_id: The identifier of the web search tool to invoke. The Amazon Web Services-managed web search
                tool is web-search.v1.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/web-search/{webSearchId}/invoke"),
            path_params=[param[str]("webSearchId", web_search_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebSearchInvokeRequest | WebSearchInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InvokeWebSearchOutput],
            error_mapper=invoke_web_search_error_mapper,
            request_options=request_options,
        )

    def list_actors(
        self,
        memory_id: str,
        *,
        body: MemoriesActorsRequest | MemoriesActorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListActorsOutput, ListActorsErrorBody]:
        """Lists all actors in an AgentCore Memory resource. We recommend using pagination to ensure that the operation
        returns quickly and successfully. To use this operation, you must have the bedrock-agentcore:ListActors
        permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list actors.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/actors"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesActorsRequest | MemoriesActorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListActorsOutput],
            error_mapper=list_actors_error_mapper,
            request_options=request_options,
        )

    def list_agent_runtime_versions_by_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListAgentRuntimeVersionsByCapacityProviderOutput, ListAgentRuntimeVersionsByCapacityProviderErrorBody
    ]:
        """Lists the agent runtime versions that are associated with a capacity provider. Use this operation to identify
        the runtimes you must disassociate before you can delete the capacity provider. Results are paginated; use the
        nextToken parameter to retrieve additional results.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/capacity-providers/{capacityProviderId}/runtime-versions"
            ),
            path_params=[param[str]("capacityProviderId", capacity_provider_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAgentRuntimeVersionsByCapacityProviderOutput],
            error_mapper=list_agent_runtime_versions_by_capacity_provider_error_mapper,
            request_options=request_options,
        )

    def list_automated_reasoning_policy_test_results(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAutomatedReasoningPolicyTestResultsResponse, ListAutomatedReasoningPolicyTestResultsErrorBody]:
        """Lists test results for an Automated Reasoning policy, showing how the policy performed against various test
        scenarios and validation checks.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose test results you want to
                list.
            build_workflow_id: The unique identifier of the build workflow whose test results you want to list.
            next_token: A pagination token from a previous request to continue listing test results from where the
                previous request left off.
            max_results: The maximum number of test results to return in a single response. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-results"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAutomatedReasoningPolicyTestResultsResponse],
            error_mapper=list_automated_reasoning_policy_test_results_error_mapper,
            request_options=request_options,
        )

    def list_data_automation_library_entities(
        self,
        library_arn: str,
        entity_type: EntityTypeOrStr,
        *,
        body: (
            DataAutomationLibrariesEntityTypeEntitiesRequest
            | DataAutomationLibrariesEntityTypeEntitiesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataAutomationLibraryEntitiesResponse, ListDataAutomationLibraryEntitiesErrorBody]:
        """Lists all stored entities in the library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            entity_type: The entity type for which the entity list is requested
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/entityType/{entityType}/entities/"
            ),
            path_params=[param[str]("libraryArn", library_arn), param[EntityTypeOrStr]("entityType", entity_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesEntityTypeEntitiesRequest
                    | DataAutomationLibrariesEntityTypeEntitiesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataAutomationLibraryEntitiesResponse],
            error_mapper=list_data_automation_library_entities_error_mapper,
            request_options=request_options,
        )

    def list_foundation_model_agreement_offers(
        self,
        model_id: str,
        *,
        offer_type: OfferTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFoundationModelAgreementOffersResponse, ListFoundationModelAgreementOffersErrorBody]:
        """Get the offers associated with the specified model.

        Args:
            model_id: Model Id of the foundation model.
            offer_type: Type of offer associated with the model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/list-foundation-model-agreement-offers/{modelId}"
            ),
            path_params=[param[str]("modelId", model_id)],
            query_params=[param[OfferTypeOrStr | None]("offerType", offer_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFoundationModelAgreementOffersResponse],
            error_mapper=list_foundation_model_agreement_offers_error_mapper,
            request_options=request_options,
        )

    def list_memory_extraction_jobs(
        self,
        memory_id: str,
        *,
        body: MemoriesExtractionJobsRequest | MemoriesExtractionJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMemoryExtractionJobsOutput, ListMemoryExtractionJobsErrorBody]:
        """Lists all long-term memory extraction jobs that are eligible to be started with optional filtering. To use
        this operation, you must have the bedrock-agentcore:ListMemoryExtractionJobs permission.

        Args:
            memory_id: The unique identifier of the memory to list extraction jobs for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/extractionJobs"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesExtractionJobsRequest | MemoriesExtractionJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMemoryExtractionJobsOutput],
            error_mapper=list_memory_extraction_jobs_error_mapper,
            request_options=request_options,
        )

    def list_model_invocation_jobs(
        self,
        *,
        submit_time_after: RFC3339DateTime | None = None,
        submit_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockOperationsApiOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListModelInvocationJobsResponse, ListModelInvocationJobsErrorBody]:
        """Lists all batch inference jobs in the account. For more information, see View details about a batch inference
        job.

        Args:
            submit_time_after: Specify a time to filter for batch inference jobs that were submitted after the time you
                specify.
            submit_time_before: Specify a time to filter for batch inference jobs that were submitted before the time
                you specify.
            status_equals: Specify a status to filter for batch inference jobs whose statuses match the string you
                specify. The following statuses are possible: Submitted – This job has been submitted to a queue for
                validation. Validating – This job is being validated for the requirements described in Format and upload
                your batch inference data. The criteria include the following: Your IAM service role has access to the
                Amazon S3 buckets containing your files. Your files are .jsonl files and each individual record is a
                JSON object in the correct format. Note that validation doesn't check if the modelInput value matches
            name_contains: Specify a string to filter for batch inference jobs whose names contain the string.
            max_results: The maximum number of results to return. If there are more results than the number that you
                specify, a nextToken value is returned. Use the nextToken in a request to return the next batch of
                results.
            next_token: If there were more results than the value you specified in the maxResults field in a previous
                ListModelInvocationJobs request, the response would have returned a nextToken value. To see the next
                batch of results, send the nextToken value in another request.
            sort_by: An attribute by which to sort the results.
            sort_order: Specifies whether to sort the results by ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-invocation-jobs"
            ),
            query_params=[
                param[RFC3339DateTime | None]("submitTimeAfter", submit_time_after),
                param[RFC3339DateTime | None]("submitTimeBefore", submit_time_before),
                param[StatusEqualsAmazonBedrockOperationsApiOrStr | None]("statusEquals", status_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListModelInvocationJobsResponse],
            error_mapper=list_model_invocation_jobs_error_mapper,
            request_options=request_options,
        )

    def list_payment_connectors(
        self,
        payment_manager_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentConnectorsResponse, ListPaymentConnectorsErrorBody]:
        """Lists all payment connectors for a specified payment manager.

        Args:
            payment_manager_id: The unique identifier of the payment manager whose connectors to list.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors-list"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPaymentConnectorsResponse],
            error_mapper=list_payment_connectors_error_mapper,
            request_options=request_options,
        )

    def list_policy_engine_summaries(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyEngineSummariesResponse, ListPolicyEngineSummariesErrorBody]:
        """Retrieves a paginated list of metadata-only policy engine summaries without decrypting customer content. This
        lightweight read operation returns resource identifiers, status, and timestamps for each policy engine, but does
        not include descriptions or status reasons. Because this operation does not require access to the customer's KMS
        key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            next_token: A pagination token returned from a previous ListPolicyEngineSummaries call. Use this token to
                retrieve the next page of results when the response is paginated.
            max_results: The maximum number of policy engine summaries to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engine-summaries"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyEngineSummariesResponse],
            error_mapper=list_policy_engine_summaries_error_mapper,
            request_options=request_options,
        )

    def list_policy_generation_assets(
        self,
        policy_generation_id: str,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGenerationAssetsResponse, ListPolicyGenerationAssetsErrorBody]:
        """Retrieves a list of generated policy assets from a policy generation request within the AgentCore Policy
        system. This operation returns the actual Dogwood policies and related artifacts produced by the AI-powered
        policy generation process, allowing users to review and select from multiple generated policy options.

        Args:
            policy_generation_id: The unique identifier of the policy generation request whose assets are to be
                retrieved. This must be a valid generation ID from a previous StartPolicyGeneration call that has
                completed processing.
            policy_engine_id: The unique identifier of the policy engine associated with the policy generation request.
                This provides the context for the generation operation and ensures assets are retrieved from the correct
                policy engine.
            next_token: A pagination token returned from a previous ListPolicyGenerationAssets call. Use this token to
                retrieve the next page of assets when the response is paginated due to large numbers of generated policy
                options.
            max_results: The maximum number of policy generation assets to return in a single response. If not
                specified, the default is 10 assets per page, with a maximum of 100 per page. This helps control
                response size when dealing with policy generations that produce many alternative policy options.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generations/{policyGenerationId}/assets"
            ),
            path_params=[
                param[str]("policyGenerationId", policy_generation_id),
                param[str]("policyEngineId", policy_engine_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyGenerationAssetsResponse],
            error_mapper=list_policy_generation_assets_error_mapper,
            request_options=request_options,
        )

    def list_policy_generation_summaries(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGenerationSummariesResponse, ListPolicyGenerationSummariesErrorBody]:
        """Retrieves a paginated list of metadata-only policy generation summaries within a policy engine without
        decrypting customer content. This lightweight read operation returns resource identifiers, status, timestamps,
        and findings for each policy generation, but does not include status reasons. Because this operation does not
        require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration
        scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy generation summaries to retrieve.
            next_token: A pagination token returned from a previous ListPolicyGenerationSummaries call. Use this token
                to retrieve the next page of results when the response is paginated.
            max_results: The maximum number of policy generation summaries to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generation-summaries"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyGenerationSummariesResponse],
            error_mapper=list_policy_generation_summaries_error_mapper,
            request_options=request_options,
        )

    def list_policy_summaries(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        target_resource_scope: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicySummariesResponse, ListPolicySummariesErrorBody]:
        """Retrieves a paginated list of metadata-only policy summaries within a policy engine without decrypting
        customer content. This lightweight read operation returns resource identifiers, status, and timestamps for each
        policy, but does not include policy definitions, descriptions, or status reasons. Because this operation does
        not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration
        scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy summaries to retrieve.
            next_token: A pagination token returned from a previous ListPolicySummaries call. Use this token to retrieve
                the next page of results when the response is paginated.
            max_results: The maximum number of policy summaries to return in a single response.
            target_resource_scope: Optional filter to list policy summaries that apply to a specific resource scope or
                resource type. This helps narrow down results to those relevant for particular Amazon Web Services
                resources, agent tools, or operational contexts within the policy engine ecosystem.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-summaries"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("targetResourceScope", target_resource_scope),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicySummariesResponse],
            error_mapper=list_policy_summaries_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self,
        *,
        body: (
            ListTagsForResourceRequestListTagsForResource | ListTagsForResourceRequestListTagsForResourceDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """List the tags associated with the specified resource. For more information, see Tagging resources in the
        Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/listTagsForResource"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListTagsForResourceRequestListTagsForResource | ListTagsForResourceRequestListTagsForResourceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_amazon_bedrock_operations_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BedrockAgentListTagsForResourceResponse, ListTagsForResourceAmazonBedrockOperationsApiErrorBody]:
        """List all the tags for the resource you specify.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to list tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BedrockAgentListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_amazon_bedrock_operations_api_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_amazon_bedrock_operations_api_post(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceAmazonBedrockOperationsApiPostErrorBody]:
        """List tags for an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_amazon_bedrock_operations_api_post_error_mapper,
            request_options=request_options,
        )

    def optimize_prompt(
        self,
        *,
        body: OptimizePromptRequest | OptimizePromptRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[OptimizePromptResponse, OptimizePromptErrorBody]:
        """Optimizes a prompt for the task that you specify. For more information, see Optimize a prompt in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/optimize-prompt"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OptimizePromptRequest | OptimizePromptRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[OptimizePromptResponse],
            error_mapper=optimize_prompt_error_mapper,
            request_options=request_options,
        )

    def put_account_data_retention(
        self,
        *,
        body: DataRetentionRequest | DataRetentionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAccountDataRetentionResponse, PutAccountDataRetentionErrorBody]:
        """Sets the account-wide data retention mode for Amazon Bedrock.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/data-retention"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataRetentionRequest | DataRetentionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutAccountDataRetentionResponse],
            error_mapper=put_account_data_retention_error_mapper,
            request_options=request_options,
        )

    def put_use_case_for_model_access(
        self,
        *,
        body: UseCaseForModelAccessRequest | UseCaseForModelAccessRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutUseCaseForModelAccessErrorBody]:
        """Put usecase for model access.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/use-case-for-model-access"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UseCaseForModelAccessRequest | UseCaseForModelAccessRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_use_case_for_model_access_error_mapper,
            request_options=request_options,
        )

    def register_marketplace_model_endpoint(
        self,
        endpoint_identifier: str,
        *,
        body: (
            MarketplaceModelEndpointsRegistrationRequest | MarketplaceModelEndpointsRegistrationRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterMarketplaceModelEndpointResponse, RegisterMarketplaceModelEndpointErrorBody]:
        """Registers an existing Amazon SageMaker endpoint with Amazon Bedrock Marketplace, allowing it to be used with
        Amazon Bedrock APIs.

        Args:
            endpoint_identifier: The ARN of the Amazon SageMaker endpoint you want to register with Amazon Bedrock
                Marketplace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointIdentifier}/registration"
            ),
            path_params=[param[str]("endpointIdentifier", endpoint_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MarketplaceModelEndpointsRegistrationRequest | MarketplaceModelEndpointsRegistrationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterMarketplaceModelEndpointResponse],
            error_mapper=register_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    def rerank(
        self,
        *,
        body: RerankRequest | RerankRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RerankResponse, RerankErrorBody]:
        """Reranks the relevance of sources based on queries. For more information, see Improve the relevance of query
        responses with a reranker model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/rerank"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RerankRequest | RerankRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RerankResponse],
            error_mapper=rerank_error_mapper,
            request_options=request_options,
        )

    def retrieve(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesRetrieveRequest | KnowledgebasesRetrieveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RetrieveResponse, RetrieveErrorBody]:
        """Queries a knowledge base and retrieves information from it.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/knowledgebases/{knowledgeBaseId}/retrieve"),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[KnowledgebasesRetrieveRequest | KnowledgebasesRetrieveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RetrieveResponse],
            error_mapper=retrieve_error_mapper,
            request_options=request_options,
        )

    def retrieve_and_generate(
        self,
        *,
        body: RetrieveAndGenerateRequest | RetrieveAndGenerateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RetrieveAndGenerateResponse, RetrieveAndGenerateErrorBody]:
        """Queries a knowledge base and generates responses based on the retrieved results and using the specified
        foundation model or inference profile. The response only cites sources that are relevant to the query. This API
        cannot be used with managed knowledge bases. Use AgenticRetrieveStream or Retrieve with managed knowledge bases.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/retrieveAndGenerate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetrieveAndGenerateRequest | RetrieveAndGenerateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RetrieveAndGenerateResponse],
            error_mapper=retrieve_and_generate_error_mapper,
            request_options=request_options,
        )

    def retrieve_and_generate_stream(
        self,
        *,
        body: RetrieveAndGenerateStreamRequest | RetrieveAndGenerateStreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RetrieveAndGenerateStreamResponse, RetrieveAndGenerateStreamErrorBody]:
        """Queries a knowledge base and generates responses based on the retrieved results, with output in streaming
        format. This API cannot be used with managed knowledge bases. Use AgenticRetrieveStream or Retrieve with managed
        knowledge bases. The CLI doesn't support streaming operations in Amazon Bedrock, including
        InvokeModelWithResponseStream. This operation requires permission for the bedrock:RetrieveAndGenerate action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/retrieveAndGenerateStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetrieveAndGenerateStreamRequest | RetrieveAndGenerateStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RetrieveAndGenerateStreamResponse],
            error_mapper=retrieve_and_generate_stream_error_mapper,
            request_options=request_options,
        )

    def retrieve_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesRetrieveRequest | MemoriesRetrieveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RetrieveMemoryRecordsOutput, RetrieveMemoryRecordsErrorBody]:
        """Searches for and retrieves memory records from an AgentCore Memory resource based on specified search
        criteria. We recommend using pagination to ensure that the operation returns quickly and successfully. To use
        this operation, you must have the bedrock-agentcore:RetrieveMemoryRecords permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to retrieve memory records.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/retrieve"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesRetrieveRequest | MemoriesRetrieveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RetrieveMemoryRecordsOutput],
            error_mapper=retrieve_memory_records_error_mapper,
            request_options=request_options,
        )

    def rotate_payment_connector_credentials(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        body: (
            PaymentsManagersConnectorsRotateCredentialsRequest
            | PaymentsManagersConnectorsRotateCredentialsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RotatePaymentConnectorCredentialsResponse, RotatePaymentConnectorCredentialsErrorBody]:
        """Replaces the service-managed credentials of a payment connector with newly issued credentials. Use this
        operation only for payment connectors with a provisionMode of QUICK_CREATE. For payment connectors with a
        provisionMode of MANUAL, call UpdatePaymentCredentialProvider instead after rotating credentials with the
        payment provider directly. The rotation finishes before the response is returned, and only one rotation runs at
        a time for a given payment connector. When it succeeds, the new credential is in effect and the payment
        connector stays in the READY state. When it fails, an error is returned, the payment connector and its existing
        credential are left unchanged, and you can retry the request. Rotation replaces the credential on the
        connector's credential provider, so every payment connector that uses that provider is affected. Replace any
        copy of the previous credential that you use outside AgentCore.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector whose credentials you want to rotate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}/rotate-credentials"
            ),
            path_params=[
                param[str]("paymentManagerId", payment_manager_id),
                param[str]("paymentConnectorId", payment_connector_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    PaymentsManagersConnectorsRotateCredentialsRequest
                    | PaymentsManagersConnectorsRotateCredentialsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RotatePaymentConnectorCredentialsResponse],
            error_mapper=rotate_payment_connector_credentials_error_mapper,
            request_options=request_options,
        )

    def save_browser_session_profile(
        self,
        profile_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowserProfilesSaveRequest | BrowserProfilesSaveRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SaveBrowserSessionProfileResponse, SaveBrowserSessionProfileErrorBody]:
        """Saves the current state of a browser session as a reusable profile in Amazon Bedrock AgentCore. A browser
        profile captures persistent browser data such as cookies and local storage from an active session, enabling you
        to reuse this data in future browser sessions. To save a browser session profile, you must specify the profile
        identifier, browser identifier, and session ID. The session must be active when saving the profile. Once saved,
        the profile can be used with the StartBrowserSession operation to initialize new sessions with the stored
        browser state. Browser profiles are useful for scenarios that require persistent authentication, maintaining
        user preferences across sessions, or continuing tasks that depend on previously stored browser data. The
        following operations are related to SaveBrowserSessionProfile: StartBrowserSession GetBrowserSession

        Args:
            profile_identifier: The unique identifier for the browser profile. This identifier is used to reference the
                profile when starting new browser sessions. The identifier must follow the pattern of an alphanumeric
                name (up to 48 characters) followed by a hyphen and a 10-character alphanumeric suffix.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/browser-profiles/{profileIdentifier}/save"),
            path_params=[param[str]("profileIdentifier", profile_identifier)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BrowserProfilesSaveRequest | BrowserProfilesSaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SaveBrowserSessionProfileResponse],
            error_mapper=save_browser_session_profile_error_mapper,
            request_options=request_options,
        )

    def search_registry_records(
        self,
        *,
        body: RegistryRecordsSearchRequest | RegistryRecordsSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchRegistryRecordsResponse, SearchRegistryRecordsErrorBody]:
        """Searches for registry records using semantic, lexical, or hybrid queries. Returns metadata for matching
        records ordered by relevance within the specified registry.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/registry-records/search"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistryRecordsSearchRequest | RegistryRecordsSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchRegistryRecordsResponse],
            error_mapper=search_registry_records_error_mapper,
            request_options=request_options,
        )

    def start_automated_reasoning_policy_build_workflow(
        self,
        policy_arn: str,
        build_workflow_type: BuildWorkflowTypeAmazonBedrockOperationsApiOrStr,
        *,
        x_amz_client_token: str | None = None,
        body: (
            AutomatedReasoningPolicyBuildWorkflowSource | AutomatedReasoningPolicyBuildWorkflowSourceDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        StartAutomatedReasoningPolicyBuildWorkflowResponse, StartAutomatedReasoningPolicyBuildWorkflowErrorBody
    ]:
        """Starts a new build workflow for an Automated Reasoning policy. This initiates the process of analyzing source
        documents and generating policy rules, variables, and types.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to start the build
                workflow.
            build_workflow_type: The type of build workflow to start (e.g., DOCUMENT_INGESTION for processing new
                documents, POLICY_REPAIR for fixing existing policies).
            x_amz_client_token: A unique, case-sensitive identifier to ensure that the operation completes no more than
                once. If this token matches a previous request, Amazon Bedrock ignores the request but doesn't return an
                error.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowType}/start"
            ),
            path_params=[
                param[str]("policyArn", policy_arn),
                param[BuildWorkflowTypeAmazonBedrockOperationsApiOrStr]("buildWorkflowType", build_workflow_type),
            ],
            headers=[
                param[str | None]("x-amz-client-token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                AutomatedReasoningPolicyBuildWorkflowSource | AutomatedReasoningPolicyBuildWorkflowSourceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAutomatedReasoningPolicyBuildWorkflowResponse],
            error_mapper=start_automated_reasoning_policy_build_workflow_error_mapper,
            request_options=request_options,
        )

    def start_automated_reasoning_policy_test_workflow(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest
            | AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        StartAutomatedReasoningPolicyTestWorkflowResponse, StartAutomatedReasoningPolicyTestWorkflowErrorBody
    ]:
        """Initiates a test workflow to validate Automated Reasoning policy tests. The workflow executes the specified
        tests against the policy and generates validation results.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to test.
            build_workflow_id: The build workflow identifier. The build workflow must show a COMPLETED status before
                running tests.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-workflows"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest
                    | AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAutomatedReasoningPolicyTestWorkflowResponse],
            error_mapper=start_automated_reasoning_policy_test_workflow_error_mapper,
            request_options=request_options,
        )

    def start_memory_extraction_job(
        self,
        memory_id: str,
        *,
        body: MemoriesExtractionJobsStartRequest | MemoriesExtractionJobsStartRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMemoryExtractionJobOutput, StartMemoryExtractionJobErrorBody]:
        """Starts a memory extraction job that processes events that failed extraction previously in an AgentCore Memory
        resource and produces structured memory records. When earlier extraction attempts have left events unprocessed,
        this job will pick up and extract those as well. To use this operation, you must have the
        bedrock-agentcore:StartMemoryExtractionJob permission.

        Args:
            memory_id: The unique identifier of the memory for which to start extraction jobs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/extractionJobs/start"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesExtractionJobsStartRequest | MemoriesExtractionJobsStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartMemoryExtractionJobOutput],
            error_mapper=start_memory_extraction_job_error_mapper,
            request_options=request_options,
        )

    def stop_runtime_session(
        self,
        agent_runtime_arn: str,
        x_amzn_bedrock_agent_core_runtime_session_id: str,
        *,
        qualifier: str | None = None,
        body: RuntimesStopruntimesessionRequest | RuntimesStopruntimesessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StopRuntimeSessionResponse, StopRuntimeSessionErrorBody]:
        """Stops a session that is running in an running AgentCore Runtime agent.

        Args:
            agent_runtime_arn: The ARN of the agent that contains the session that you want to stop.
            x_amzn_bedrock_agent_core_runtime_session_id: The ID of the session that you want to stop.
            qualifier: Optional qualifier to specify an agent alias, such as prodcode&gt; or dev. If you don't provide a
                value, the DEFAULT alias is used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runtimes/{agentRuntimeArn}/stopruntimesession"),
            path_params=[param[str]("agentRuntimeArn", agent_runtime_arn)],
            query_params=[param[str | None]("qualifier", qualifier)],
            headers=[
                param[str]("X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[RuntimesStopruntimesessionRequest | RuntimesStopruntimesessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopRuntimeSessionResponse],
            error_mapper=stop_runtime_session_error_mapper,
            request_options=request_options,
        )

    def submit_registry_record_for_approval(
        self, registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SubmitRegistryRecordForApprovalResponse, SubmitRegistryRecordForApprovalErrorBody]:
        """Submits a registry record for approval. This transitions the record from DRAFT status to PENDING_APPROVAL
        status. If the registry has auto-approval enabled, the record is automatically approved.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to submit for approval. You can specify either the Amazon
                Resource Name (ARN) or the ID of the record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}/submit-for-approval"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SubmitRegistryRecordForApprovalResponse],
            error_mapper=submit_registry_record_for_approval_error_mapper,
            request_options=request_options,
        )

    def synchronize_gateway_targets(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysSynchronizeTargetsRequest | GatewaysSynchronizeTargetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SynchronizeGatewayTargetsResponse, SynchronizeGatewayTargetsErrorBody]:
        """Synchronizes the gateway targets by fetching the latest tool definitions from the target endpoints. You
        cannot synchronize a target that is in a pending authorization state (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH,
        or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete or fail before synchronizing. You cannot
        synchronize a target that has a static tool schema (mcpToolSchema) configured. Remove the static schema through
        an UpdateGatewayTarget call to enable dynamic tool synchronization.

        Args:
            gateway_identifier: The gateway Identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/synchronizeTargets"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysSynchronizeTargetsRequest | GatewaysSynchronizeTargetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SynchronizeGatewayTargetsResponse],
            error_mapper=synchronize_gateway_targets_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        *,
        body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Associate tags with a resource. For more information, see Tagging resources in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/tagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource_amazon_bedrock_operations_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAmazonBedrockOperationsApiErrorBody]:
        """Associate tags with a resource. For more information, see Tagging resources in the Amazon Bedrock User Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_amazon_bedrock_operations_api_error_mapper,
            request_options=request_options,
        )

    def tag_resource_amazon_bedrock_operations_api_variant_dygmkn(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody]:
        """Tag an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_amazon_bedrock_operations_api_variant_dygmkn_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self,
        *,
        body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Remove one or more tags from a resource. For more information, see Tagging resources in the Amazon Bedrock
        User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/untagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource_amazon_bedrock_operations_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceAmazonBedrockOperationsApiErrorBody]:
        """Remove tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource from which to remove tags.
            tag_keys: A list of keys of the tags to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_amazon_bedrock_operations_api_error_mapper,
            request_options=request_options,
        )

    def untag_resource_amazon_bedrock_operations_api_post(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceAmazonBedrockOperationsApiPostErrorBody]:
        """Untag an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_amazon_bedrock_operations_api_post_error_mapper,
            request_options=request_options,
        )

    def update_automated_reasoning_policy_annotations(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest
            | AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        UpdateAutomatedReasoningPolicyAnnotationsResponse, UpdateAutomatedReasoningPolicyAnnotationsErrorBody
    ]:
        """Updates the annotations for an Automated Reasoning policy build workflow. This allows you to modify extracted
        rules, variables, and types before finalizing the policy.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to
                update.
            build_workflow_id: The unique identifier of the build workflow whose annotations you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/annotations"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest
                    | AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateAutomatedReasoningPolicyAnnotationsResponse],
            error_mapper=update_automated_reasoning_policy_annotations_error_mapper,
            request_options=request_options,
        )

    def update_memory(
        self,
        memory_id: str,
        *,
        body: MemoriesUpdateRequest | MemoriesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMemoryOutput, UpdateMemoryErrorBody]:
        """Update an Amazon Bedrock AgentCore Memory resource memory.

        Args:
            memory_id: The unique identifier of the memory to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/{memoryId}/update"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesUpdateRequest | MemoriesUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateMemoryOutput],
            error_mapper=update_memory_error_mapper,
            request_options=request_options,
        )

    def update_registry_record_status(
        self,
        registry_id: str,
        record_id: str,
        *,
        body: RegistriesRecordsStatusRequest | RegistriesRecordsStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRegistryRecordStatusResponse, UpdateRegistryRecordStatusErrorBody]:
        """Updates the status of a registry record. Use this operation to approve, reject, or deprecate a registry
        record.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to update the status for. You can specify either the Amazon
                Resource Name (ARN) or the ID of the record.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}/status"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistriesRecordsStatusRequest | RegistriesRecordsStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRegistryRecordStatusResponse],
            error_mapper=update_registry_record_status_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def agentic_retrieve_stream(
        self,
        *,
        body: AgenticRetrieveStreamRequest | AgenticRetrieveStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AgenticRetrieveStreamResponse, AgenticRetrieveStreamErrorBody]:
        """Retrieves information from one or more knowledge bases using an agentic approach. Agentic retrieval uses a
        foundation model to intelligently decompose complex queries into sub-queries and iteratively retrieve relevant
        information from your knowledge bases. This approach improves retrieval accuracy for complex, multi-step
        questions that a single retrieval pass might not fully address. The operation returns results through a stream
        that includes retrieval results, trace events for visibility into the process, and a generated response
        synthesized from the results by default, which can be turned off.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/agenticRetrieveStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AgenticRetrieveStreamRequest | AgenticRetrieveStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AgenticRetrieveStreamResponse],
            error_mapper=agentic_retrieve_stream_error_mapper,
            request_options=request_options,
        )

    async def apply_guardrail(
        self,
        guardrail_identifier: str,
        guardrail_version: str,
        *,
        body: GuardrailVersionApplyRequest | GuardrailVersionApplyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApplyGuardrailResponse, ApplyGuardrailErrorBody]:
        """The action to apply a guardrail. For troubleshooting some of the common errors you might encounter when using
        the ApplyGuardrail API, see Troubleshooting Amazon Bedrock API Error Codes in the Amazon Bedrock User Guide

        Args:
            guardrail_identifier: The guardrail identifier used in the request to apply the guardrail.
            guardrail_version: The guardrail version used in the request to apply the guardrail.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api(
                "/guardrail/{guardrailIdentifier}/version/{guardrailVersion}/apply"
            ),
            path_params=[
                param[str]("guardrailIdentifier", guardrail_identifier),
                param[str]("guardrailVersion", guardrail_version),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailVersionApplyRequest | GuardrailVersionApplyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApplyGuardrailResponse],
            error_mapper=apply_guardrail_error_mapper,
            request_options=request_options,
        )

    async def cancel_automated_reasoning_policy_build_workflow(
        self, policy_arn: str, build_workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelAutomatedReasoningPolicyBuildWorkflowErrorBody]:
        """Cancels a running Automated Reasoning policy build workflow. This stops the policy generation process and
        prevents further processing of the source documents.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow you want
                to cancel.
            build_workflow_id: The unique identifier of the build workflow to cancel. You can get this ID from the
                StartAutomatedReasoningPolicyBuildWorkflow response or by listing build workflows.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/cancel"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_automated_reasoning_policy_build_workflow_error_mapper,
            request_options=request_options,
        )

    async def check_ingested_document_acl(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest
            | KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CheckIngestedDocumentAclResponse, CheckIngestedDocumentAclErrorBody]:
        """Checks whether a user has access to a specific document by verifying against the ingested access control list
        (ACL) in a knowledge base. Use this operation to validate that document-level access control is working as
        expected after ingestion. To use this operation, you must have the bedrock:CheckIngestedDocumentAcl permission.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/check-ingested-document-acl"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest
                    | KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CheckIngestedDocumentAclResponse],
            error_mapper=check_ingested_document_acl_error_mapper,
            request_options=request_options,
        )

    async def copy_blueprint_stage(
        self,
        blueprint_arn: str,
        *,
        body: BlueprintsCopyStageRequest | BlueprintsCopyStageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CopyBlueprintStageErrorBody]:
        """Copies a Blueprint from one stage to another

        Args:
            blueprint_arn: Blueprint to be copied
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/blueprints/{blueprintArn}/copy-stage"),
            path_params=[param[str]("blueprintArn", blueprint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BlueprintsCopyStageRequest | BlueprintsCopyStageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=copy_blueprint_stage_error_mapper,
            request_options=request_options,
        )

    async def count_tokens(
        self,
        model_id: str,
        *,
        body: ModelCountTokensRequest | ModelCountTokensRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CountTokensResponse, CountTokensErrorBody]:
        """Returns the token count for a given inference request. This operation helps you estimate token usage before
        sending requests to foundation models by returning the token count that would be used if the same input were
        sent to the model in an inference request. Token counting is model-specific because different models use
        different tokenization strategies. The token count returned by this operation will match the token count that
        would be charged if the same input were sent to the model in an InvokeModel or Converse request. You can use
        this operation to: Estimate costs before sending inference requests. Optimize prompts to fit within token
        limits. Plan for token usage in your applications. This operation accepts the same input formats as InvokeModel
        and Converse, allowing you to count tokens for both raw text inputs and structured conversation formats. The
        following operations are related to CountTokens: InvokeModel - Sends inference requests to foundation models
        Converse - Sends conversation-based inference requests to foundation models

        Args:
            model_id: The unique identifier or ARN of the foundation model to use for token counting. Each model
                processes tokens differently, so the token count is specific to the model you specify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/model/{modelId}/count-tokens"),
            path_params=[param[str]("modelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelCountTokensRequest | ModelCountTokensRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CountTokensResponse],
            error_mapper=count_tokens_error_mapper,
            request_options=request_options,
        )

    async def create_automated_reasoning_policy_version(
        self,
        policy_arn: str,
        *,
        body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateAutomatedReasoningPolicyVersionResponse, CreateAutomatedReasoningPolicyVersionErrorBody]:
        """Creates a new version of an existing Automated Reasoning policy. This allows you to iterate on your policy
        rules while maintaining previous versions for rollback or comparison purposes.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to create a version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/versions"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateAutomatedReasoningPolicyVersionResponse],
            error_mapper=create_automated_reasoning_policy_version_error_mapper,
            request_options=request_options,
        )

    async def create_foundation_model_agreement(
        self,
        *,
        body: CreateFoundationModelAgreementRequest | CreateFoundationModelAgreementRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFoundationModelAgreementResponse, CreateFoundationModelAgreementErrorBody]:
        """Request a model access agreement for the specified model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/create-foundation-model-agreement"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateFoundationModelAgreementRequest | CreateFoundationModelAgreementRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFoundationModelAgreementResponse],
            error_mapper=create_foundation_model_agreement_error_mapper,
            request_options=request_options,
        )

    async def create_model_invocation_job(
        self,
        *,
        body: ModelInvocationJobRequest | ModelInvocationJobRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateModelInvocationJobResponse, CreateModelInvocationJobErrorBody]:
        """Creates a batch inference job to invoke a model on multiple prompts. Format your data according to Format
        your inference data and upload it to an Amazon S3 bucket. For more information, see Process multiple prompts
        with batch inference. The response returns a jobArn that you can use to stop or get details about the job.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-invocation-job"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ModelInvocationJobRequest | ModelInvocationJobRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateModelInvocationJobResponse],
            error_mapper=create_model_invocation_job_error_mapper,
            request_options=request_options,
        )

    async def delete_foundation_model_agreement(
        self,
        *,
        body: DeleteFoundationModelAgreementRequest | DeleteFoundationModelAgreementRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteFoundationModelAgreementErrorBody]:
        """Delete the model access agreement for the specified model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/delete-foundation-model-agreement"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteFoundationModelAgreementRequest | DeleteFoundationModelAgreementRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_foundation_model_agreement_error_mapper,
            request_options=request_options,
        )

    async def delete_memory(
        self,
        memory_id: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteMemoryOutput, DeleteMemoryErrorBody]:
        """Deletes an Amazon Bedrock AgentCore Memory resource. When you delete a memory resource, it is permanently
        removed.

        Args:
            memory_id: The unique identifier of the memory to delete.
            client_token: A client token is used for keeping track of idempotent requests. It can contain a session id
                which can be around 250 chars, combined with a unique Amazon Web Services identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/{memoryId}/delete"),
            path_params=[param[str]("memoryId", memory_id)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteMemoryOutput],
            error_mapper=delete_memory_error_mapper,
            request_options=request_options,
        )

    async def deregister_marketplace_model_endpoint(
        self, endpoint_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeregisterMarketplaceModelEndpointErrorBody]:
        """Deregisters an endpoint for a model from Amazon Bedrock Marketplace. This operation removes the endpoint's
        association with Amazon Bedrock but does not delete the underlying Amazon SageMaker endpoint.

        Args:
            endpoint_arn: The Amazon Resource Name (ARN) of the endpoint you want to deregister.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointArn}/registration"
            ),
            path_params=[param[str]("endpointArn", endpoint_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=deregister_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    async def export_automated_reasoning_policy_version(
        self, policy_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ExportAutomatedReasoningPolicyVersionResponse, ExportAutomatedReasoningPolicyVersionErrorBody]:
        """Exports the policy definition for an Automated Reasoning policy version. Returns the complete policy
        definition including rules, variables, and custom variable types in a structured format.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to export. Can be either the
                unversioned ARN for the draft policy or a versioned ARN for a specific policy version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/export"
            ),
            path_params=[param[str]("policyArn", policy_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ExportAutomatedReasoningPolicyVersionResponse],
            error_mapper=export_automated_reasoning_policy_version_error_mapper,
            request_options=request_options,
        )

    async def generate_query(
        self,
        *,
        body: GenerateQueryRequest | GenerateQueryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GenerateQueryResponse, GenerateQueryErrorBody]:
        """Generates an SQL query from a natural language query. For more information, see Generate a query for
        structured data in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/generateQuery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GenerateQueryRequest | GenerateQueryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GenerateQueryResponse],
            error_mapper=generate_query_error_mapper,
            request_options=request_options,
        )

    async def get_account_data_retention(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAccountDataRetentionResponse, GetAccountDataRetentionErrorBody]:
        """Returns the account-wide data retention mode for Amazon Bedrock.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/data-retention"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAccountDataRetentionResponse],
            error_mapper=get_account_data_retention_error_mapper,
            request_options=request_options,
        )

    async def get_automated_reasoning_policy_annotations(
        self, policy_arn: str, build_workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyAnnotationsResponse, GetAutomatedReasoningPolicyAnnotationsErrorBody]:
        """Retrieves the current annotations for an Automated Reasoning policy build workflow. Annotations contain
        corrections to the rules, variables and types to be applied to the policy.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to
                retrieve.
            build_workflow_id: The unique identifier of the build workflow whose annotations you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/annotations"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutomatedReasoningPolicyAnnotationsResponse],
            error_mapper=get_automated_reasoning_policy_annotations_error_mapper,
            request_options=request_options,
        )

    async def get_automated_reasoning_policy_build_workflow_result_assets(
        self,
        policy_arn: str,
        build_workflow_id: str,
        asset_type: AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr,
        *,
        asset_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse,
        GetAutomatedReasoningPolicyBuildWorkflowResultAssetsErrorBody,
    ]:
        """Retrieves the resulting assets from a completed Automated Reasoning policy build workflow, including build
        logs, quality reports, and generated policy artifacts.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose build workflow assets you
                want to retrieve.
            build_workflow_id: The unique identifier of the build workflow whose result assets you want to retrieve.
            asset_type: The type of asset to retrieve (e.g., BUILD_LOG, QUALITY_REPORT, POLICY_DEFINITION,
                GENERATED_TEST_CASES, POLICY_SCENARIOS, FIDELITY_REPORT, ASSET_MANIFEST, SOURCE_DOCUMENT).
            asset_id: The unique identifier of the specific asset to retrieve when multiple assets of the same type
                exist. This is required when retrieving SOURCE_DOCUMENT assets, as multiple source documents may have
                been used in the workflow. The asset ID can be obtained from the asset manifest.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/result-assets"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            query_params=[
                param[AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr]("assetType", asset_type),
                param[str | None]("assetId", asset_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse],
            error_mapper=get_automated_reasoning_policy_build_workflow_result_assets_error_mapper,
            request_options=request_options,
        )

    async def get_automated_reasoning_policy_next_scenario(
        self, policy_arn: str, build_workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAutomatedReasoningPolicyNextScenarioResponse, GetAutomatedReasoningPolicyNextScenarioErrorBody]:
        """Retrieves the next test scenario for validating an Automated Reasoning policy. This is used during the
        interactive policy refinement process to test policy behavior.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which you want to get the
                next test scenario.
            build_workflow_id: The unique identifier of the build workflow associated with the test scenarios.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/scenarios"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutomatedReasoningPolicyNextScenarioResponse],
            error_mapper=get_automated_reasoning_policy_next_scenario_error_mapper,
            request_options=request_options,
        )

    async def get_automated_reasoning_policy_test_result(
        self,
        policy_arn: str,
        build_workflow_id: str,
        test_case_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAutomatedReasoningPolicyTestResultResponse, GetAutomatedReasoningPolicyTestResultErrorBody]:
        """Retrieves the test result for a specific Automated Reasoning policy test. Returns detailed validation
        findings and execution status.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy.
            build_workflow_id: The build workflow identifier. The build workflow must display a COMPLETED status to get
                results.
            test_case_id: The unique identifier of the test for which to retrieve results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-cases/{testCaseId}/test-results",
            ),
            path_params=[
                param[str]("policyArn", policy_arn),
                param[str]("buildWorkflowId", build_workflow_id),
                param[str]("testCaseId", test_case_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAutomatedReasoningPolicyTestResultResponse],
            error_mapper=get_automated_reasoning_policy_test_result_error_mapper,
            request_options=request_options,
        )

    async def get_blueprint_optimization_status(
        self, invocation_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBlueprintOptimizationStatusResponse, GetBlueprintOptimizationStatusErrorBody]:
        """API used to get blueprint optimization status.

        Args:
            invocation_arn: Invocation arn.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/getBlueprintOptimizationStatus/{invocationArn}"
            ),
            path_params=[param[str]("invocationArn", invocation_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBlueprintOptimizationStatusResponse],
            error_mapper=get_blueprint_optimization_status_error_mapper,
            request_options=request_options,
        )

    async def get_data_automation_library_entity(
        self,
        library_arn: str,
        entity_type: EntityTypeOrStr,
        entity_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDataAutomationLibraryEntityResponse, GetDataAutomationLibraryEntityErrorBody]:
        """Gets an existing entity based on entity type from the library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            entity_type: The entity type for which the entity is requested
            entity_id: Unique identifier for the entity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/entityType/{entityType}/entities/{entityId}"
            ),
            path_params=[
                param[str]("libraryArn", library_arn),
                param[EntityTypeOrStr]("entityType", entity_type),
                param[str]("entityId", entity_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataAutomationLibraryEntityResponse],
            error_mapper=get_data_automation_library_entity_error_mapper,
            request_options=request_options,
        )

    async def get_data_automation_status(
        self,
        x_amz_target: XAmzTargetGetDataAutomationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDataAutomationStatusErrorBody]:
        """API used to get data automation status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#GetDataAutomationStatus"),
            headers=[
                param[XAmzTargetGetDataAutomationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_data_automation_status_error_mapper,
            request_options=request_options,
        )

    async def get_document_content(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        document_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest
            | KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDocumentContentResponse, GetDocumentContentErrorBody]:
        """Retrieves the content of an ingested document from a knowledge base, or of an image embedded in the document.
        Returns a pre-signed URL for downloading the content. Use this operation to display the source of a Retrieve
        result.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            document_id: The unique identifier of the document to retrieve content for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/{documentId}/content"
            ),
            path_params=[
                param[str]("knowledgeBaseId", knowledge_base_id),
                param[str]("dataSourceId", data_source_id),
                param[str]("documentId", document_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest
                    | KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDocumentContentResponse],
            error_mapper=get_document_content_error_mapper,
            request_options=request_options,
        )

    async def get_execution_flow_snapshot(
        self,
        flow_identifier: str,
        flow_alias_identifier: str,
        execution_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetExecutionFlowSnapshotResponse, GetExecutionFlowSnapshotErrorBody]:
        """Retrieves the flow definition snapshot used for a flow execution. The snapshot represents the flow metadata
        and definition as it existed at the time the execution was started. Note that even if the flow is edited after
        an execution starts, the snapshot connected to the execution remains unchanged. Flow executions is in preview
        release for Amazon Bedrock and is subject to change.

        Args:
            flow_identifier: The unique identifier of the flow.
            flow_alias_identifier: The unique identifier of the flow alias used for the flow execution.
            execution_identifier: The unique identifier of the flow execution.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/flowsnapshot"
            ),
            path_params=[
                param[str]("flowIdentifier", flow_identifier),
                param[str]("flowAliasIdentifier", flow_alias_identifier),
                param[str]("executionIdentifier", execution_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetExecutionFlowSnapshotResponse],
            error_mapper=get_execution_flow_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_foundation_model_availability(
        self, model_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFoundationModelAvailabilityResponse, GetFoundationModelAvailabilityErrorBody]:
        """Get information about the Foundation model availability.

        Args:
            model_id: The model Id of the foundation model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/foundation-model-availability/{modelId}"
            ),
            path_params=[param[str]("modelId", model_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFoundationModelAvailabilityResponse],
            error_mapper=get_foundation_model_availability_error_mapper,
            request_options=request_options,
        )

    async def get_ingested_document_acl(
        self,
        knowledge_base_id: str,
        data_source_id: str,
        *,
        body: (
            KnowledgebasesDatasourcesGetIngestedDocumentAclRequest
            | KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIngestedDocumentAclResponse, GetIngestedDocumentAclErrorBody]:
        """Retrieves the ingested access control list (ACL) for a specific document in a knowledge base. Use this
        operation to inspect the allow and deny lists that were ingested for a document to troubleshoot access control
        issues. To use this operation, you must have the bedrock:GetIngestedDocumentAcl permission.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base that contains the document.
            data_source_id: The unique identifier of the data source that contains the document.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/get-ingested-document-acl"
            ),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id), param[str]("dataSourceId", data_source_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    KnowledgebasesDatasourcesGetIngestedDocumentAclRequest
                    | KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIngestedDocumentAclResponse],
            error_mapper=get_ingested_document_acl_error_mapper,
            request_options=request_options,
        )

    async def get_memory(
        self, memory_id: str, *, view: ViewOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMemoryOutput, GetMemoryErrorBody]:
        """Retrieve an existing Amazon Bedrock AgentCore Memory resource.

        Args:
            memory_id: The unique identifier of the memory to retrieve.
            view: The level of detail to return for the memory.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/{memoryId}/details"),
            path_params=[param[str]("memoryId", memory_id)],
            query_params=[param[ViewOrStr | None]("view", view)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMemoryOutput],
            error_mapper=get_memory_error_mapper,
            request_options=request_options,
        )

    async def get_memory_record2(
        self,
        memory_id: str,
        memory_record_id: str,
        *,
        namespace: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMemoryRecordOutput, GetMemoryRecord2ErrorBody]:
        """Retrieves a specific memory record from an AgentCore Memory resource. To use this operation, you must have
        the bedrock-agentcore:GetMemoryRecord permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource containing the memory record.
            memory_record_id: The identifier of the memory record to retrieve.
            namespace: The namespace of the memory record to retrieve. This value is used for IAM condition key
                authorization.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/memories/{memoryId}/memoryRecord/{memoryRecordId}"),
            path_params=[param[str]("memoryId", memory_id), param[str]("memoryRecordId", memory_record_id)],
            query_params=[param[str | None]("namespace", namespace)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMemoryRecordOutput],
            error_mapper=get_memory_record2_error_mapper,
            request_options=request_options,
        )

    async def get_model_invocation_job(
        self, job_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetModelInvocationJobResponse, GetModelInvocationJobErrorBody]:
        """Gets details about a batch inference job. For more information, see Monitor batch inference jobs

        Args:
            job_identifier: The Amazon Resource Name (ARN) of the batch inference job.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-invocation-job/{jobIdentifier}"
            ),
            path_params=[param[str]("jobIdentifier", job_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetModelInvocationJobResponse],
            error_mapper=get_model_invocation_job_error_mapper,
            request_options=request_options,
        )

    async def get_policy_engine_summary(
        self, policy_engine_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicyEngineSummaryResponse, GetPolicyEngineSummaryErrorBody]:
        """Retrieves a metadata-only summary of a specific policy engine without decrypting customer content. This
        lightweight read operation returns resource identifiers, status, timestamps, and the encryption key ARN, but
        does not include the description or status reasons. Because this operation does not require access to the
        customer's KMS key, it is suitable for resource discovery, inventory, and integration scenarios where only
        metadata is needed.

        Args:
            policy_engine_id: The unique identifier of the policy engine to retrieve the summary for. This must be a
                valid policy engine ID that exists within the account.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engine-summaries/{policyEngineId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyEngineSummaryResponse],
            error_mapper=get_policy_engine_summary_error_mapper,
            request_options=request_options,
        )

    async def get_policy_generation_summary(
        self,
        policy_generation_id: str,
        policy_engine_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPolicyGenerationSummaryResponse, GetPolicyGenerationSummaryErrorBody]:
        """Retrieves a metadata-only summary of a specific policy generation request without decrypting customer
        content. This lightweight read operation returns resource identifiers, status, timestamps, and findings, but
        does not include status reasons. Because this operation does not require access to the customer's KMS key, it is
        suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            policy_generation_id: The unique identifier of the policy generation request to retrieve the summary for.
            policy_engine_id: The identifier of the policy engine associated with the policy generation request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generation-summaries/{policyGenerationId}"
            ),
            path_params=[
                param[str]("policyGenerationId", policy_generation_id),
                param[str]("policyEngineId", policy_engine_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicyGenerationSummaryResponse],
            error_mapper=get_policy_generation_summary_error_mapper,
            request_options=request_options,
        )

    async def get_policy_summary(
        self, policy_engine_id: str, policy_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPolicySummaryResponse, GetPolicySummaryErrorBody]:
        """Retrieves a metadata-only summary of a specific policy without decrypting customer content. This lightweight
        read operation returns resource identifiers, status, and timestamps, but does not include the policy definition,
        description, or status reasons. Because this operation does not require access to the customer's KMS key, it is
        suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine that manages the policy to retrieve the summary for.
            policy_id: The unique identifier of the policy to retrieve the summary for. This must be a valid policy ID
                that exists within the specified policy engine.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-summaries/{policyId}"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id), param[str]("policyId", policy_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPolicySummaryResponse],
            error_mapper=get_policy_summary_error_mapper,
            request_options=request_options,
        )

    async def get_use_case_for_model_access(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetUseCaseForModelAccessResponse, GetUseCaseForModelAccessErrorBody]:
        """Get usecase for model access.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/use-case-for-model-access"
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUseCaseForModelAccessResponse],
            error_mapper=get_use_case_for_model_access_error_mapper,
            request_options=request_options,
        )

    async def ingest_data(
        self,
        memory_id: str,
        *,
        body: MemoriesIngestRequest | MemoriesIngestRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IngestDataOutput, IngestDataErrorBody]:
        """Submits content directly for ingestion to generate long-term memory records in a AgentCore Memory resource.
        To use this operation, you must have the bedrock-agentcore:IngestData permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource to ingest content into.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/ingest"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesIngestRequest | MemoriesIngestRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[IngestDataOutput],
            error_mapper=ingest_data_error_mapper,
            request_options=request_options,
        )

    async def invoke_agent(
        self,
        agent_id: str,
        agent_alias_id: str,
        session_id: str,
        *,
        x_amz_source_arn: str | None = None,
        body: (
            AgentsAgentAliasesSessionsSessionIdTextRequest | AgentsAgentAliasesSessionsSessionIdTextRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeAgentResponse, InvokeAgentErrorBody]:
        """Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For
        capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can
        continue to use the service as normal. For more information, see Amazon Bedrock Agents Classic availability
        change. Sends a prompt for the agent to process and respond to. Note the following fields for the request: To
        continue the same conversation with an agent, use the same sessionId value in the request. To activate trace
        enablement, turn enableTrace to true. Trace enablement helps you follow the agent's reasoning process that led
        it to the information it processed, the actions it took, and the final result it yielded. For more information,
        see Trace enablement. End a conversation by setting endSession to true. In the sessionState object, you can
        include attributes for the session or prompt or, if you configured an action group to return control, results
        from invocation of the action group. The response contains both chunk and trace attributes. The final response
        is returned in the bytes field of the chunk object. The InvokeAgent returns one chunk for the entire
        interaction. The

        Args:
            agent_id: The unique identifier of the agent to use.
            agent_alias_id: The alias of the agent to use.
            session_id: The unique identifier of the session. Use the same value across requests to continue the same
                conversation.
            x_amz_source_arn: The ARN of the resource making the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/agents/{agentId}/agentAliases/{agentAliasId}/sessions/{sessionId}/text"
            ),
            path_params=[
                param[str]("agentId", agent_id),
                param[str]("agentAliasId", agent_alias_id),
                param[str]("sessionId", session_id),
            ],
            headers=[param[str | None]("x-amz-source-arn", x_amz_source_arn), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AgentsAgentAliasesSessionsSessionIdTextRequest
                    | AgentsAgentAliasesSessionsSessionIdTextRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeAgentResponse],
            error_mapper=invoke_agent_error_mapper,
            request_options=request_options,
        )

    async def invoke_agent_runtime_command(
        self,
        agent_runtime_arn: str,
        *,
        qualifier: str | None = None,
        account_id: str | None = None,
        accept: str | None = None,
        x_amzn_bedrock_agent_core_runtime_session_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        tracestate: str | None = None,
        baggage: str | None = None,
        body: InvokeAgentRuntimeCommandRequestBody | InvokeAgentRuntimeCommandRequestBodyDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeAgentRuntimeCommandResponse, InvokeAgentRuntimeCommandErrorBody]:
        """Executes a command in a runtime session container and streams the output back to the caller. This operation
        allows you to run shell commands within the agent runtime environment and receive real-time streaming responses
        including standard output and standard error. To invoke a command, you must specify the agent runtime ARN and a
        runtime session ID. The command execution supports streaming responses, allowing you to receive output as it
        becomes available through contentStart, contentDelta, and contentStop events. To use this operation, you must
        have the bedrock-agentcore:InvokeAgentRuntimeCommand permission.

        Args:
            agent_runtime_arn: The Amazon Resource Name (ARN) of the agent runtime on which to execute the command. This
                identifies the specific agent runtime environment where the command will run.
            qualifier: The qualifier to use for the agent runtime. This is an endpoint name that points to a specific
                version. If not specified, Amazon Bedrock AgentCore uses the default endpoint of the agent runtime.
            account_id: The identifier of the Amazon Web Services account for the agent runtime resource. This parameter
                is required when you specify an agent ID instead of the full ARN for agentRuntimeArn.
            accept: The desired MIME type for the response from the agent runtime command. This tells the agent runtime
                what format to use for the response data. Common values include application/json for JSON data.
            x_amzn_bedrock_agent_core_runtime_session_id: The unique identifier of the runtime session in which to
                execute the command. This session ID is used to maintain state and context across multiple command
                invocations.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            tracestate: The trace state information for distributed tracing.
            baggage: Additional context information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runtimes/{agentRuntimeArn}/commands"),
            path_params=[param[str]("agentRuntimeArn", agent_runtime_arn)],
            query_params=[param[str | None]("qualifier", qualifier), param[str | None]("accountId", account_id)],
            headers=[
                param[str | None]("Accept", accept),
                param[str | None](
                    "X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id
                ),
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[str | None]("tracestate", tracestate),
                param[str | None]("baggage", baggage),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[InvokeAgentRuntimeCommandRequestBody | InvokeAgentRuntimeCommandRequestBodyDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeAgentRuntimeCommandResponse],
            error_mapper=invoke_agent_runtime_command_error_mapper,
            request_options=request_options,
        )

    async def invoke_blueprint_optimization_async(
        self,
        *,
        body: InvokeBlueprintOptimizationAsyncRequest | InvokeBlueprintOptimizationAsyncRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeBlueprintOptimizationAsyncResponse, InvokeBlueprintOptimizationAsyncErrorBody]:
        """Invoke an async job to perform Blueprint Optimization

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api("/invokeBlueprintOptimizationAsync"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvokeBlueprintOptimizationAsyncRequest | InvokeBlueprintOptimizationAsyncRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeBlueprintOptimizationAsyncResponse],
            error_mapper=invoke_blueprint_optimization_async_error_mapper,
            request_options=request_options,
        )

    async def invoke_code_interpreter(
        self,
        code_interpreter_identifier: str,
        *,
        x_amzn_code_interpreter_session_id: str | None = None,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: CodeInterpretersToolsInvokeRequest | CodeInterpretersToolsInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeCodeInterpreterResponse, InvokeCodeInterpreterErrorBody]:
        """Executes code within an active code interpreter session in Amazon Bedrock AgentCore. This operation processes
        the provided code, runs it in a secure environment, and returns the execution results including output, errors,
        and generated visualizations. To execute code, you must specify the code interpreter identifier, session ID, and
        the code to run in the arguments parameter. The operation returns a stream containing the execution results,
        which can include text output, error messages, and data visualizations. This operation is subject to request
        rate limiting based on your account's service quotas. The following operations are related to
        InvokeCodeInterpreter: StartCodeInterpreterSession GetCodeInterpreterSession

        Args:
            code_interpreter_identifier: The unique identifier of the code interpreter associated with the session. This
                must match the identifier used when creating the session with StartCodeInterpreterSession.
            x_amzn_code_interpreter_session_id: The unique identifier of the code interpreter session to use. This must
                be an active session created with StartCodeInterpreterSession. If the session has expired or been
                stopped, the request will fail.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/code-interpreters/{codeInterpreterIdentifier}/tools/invoke"),
            path_params=[param[str]("codeInterpreterIdentifier", code_interpreter_identifier)],
            headers=[
                param[str | None]("x-amzn-code-interpreter-session-id", x_amzn_code_interpreter_session_id),
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CodeInterpretersToolsInvokeRequest | CodeInterpretersToolsInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeCodeInterpreterResponse],
            error_mapper=invoke_code_interpreter_error_mapper,
            request_options=request_options,
        )

    async def invoke_data_automation(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, InvokeDataAutomationErrorBody]:
        """Sync API: Invoke data automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#InvokeDataAutomation"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=invoke_data_automation_error_mapper,
            request_options=request_options,
        )

    async def invoke_data_automation_async(
        self,
        x_amz_target: XAmzTargetInvokeDataAutomationAsyncOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, InvokeDataAutomationAsyncErrorBody]:
        """Async API: Invoke data automation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#InvokeDataAutomationAsync"),
            headers=[
                param[XAmzTargetInvokeDataAutomationAsyncOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=invoke_data_automation_async_error_mapper,
            request_options=request_options,
        )

    async def invoke_guardrail_checks(
        self,
        *,
        body: GuardrailChecksInvokeRequest | GuardrailChecksInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeGuardrailChecksResponse, InvokeGuardrailChecksErrorBody]:
        """Evaluates messages against inline guardrail checks. You specify the check configurations directly in the
        request, and Amazon Bedrock returns per-check results with severity or confidence scores.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api("/guardrail-checks/invoke"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GuardrailChecksInvokeRequest | GuardrailChecksInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeGuardrailChecksResponse],
            error_mapper=invoke_guardrail_checks_error_mapper,
            request_options=request_options,
        )

    async def invoke_model_with_bidirectional_stream(
        self,
        model_id: str,
        *,
        body: InvokeModelWithBidirectionalStreamInput | InvokeModelWithBidirectionalStreamInputDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeModelWithBidirectionalStreamResponse, InvokeModelWithBidirectionalStreamErrorBody]:
        """Invoke the specified Amazon Bedrock model to run inference using the bidirectional stream. The response is
        returned in a stream that remains open for 8 minutes. A single session can contain multiple prompts and
        responses from the model. The prompts to the model are provided as audio files and the model's responses are
        spoken back to the user and transcribed. It is possible for users to interrupt the model's response with a new
        prompt, which will halt the response speech. The model will retain contextual awareness of the conversation
        while pivoting to respond to the new prompt.

        Args:
            model_id: The model ID or ARN of the model ID to use. Currently, only amazon.nova-sonic-v1:0 is supported.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_async_invoke_api(
                "/model/{modelId}/invoke-with-bidirectional-stream"
            ),
            path_params=[param[str]("modelId", model_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InvokeModelWithBidirectionalStreamInput | InvokeModelWithBidirectionalStreamInputDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeModelWithBidirectionalStreamResponse],
            error_mapper=invoke_model_with_bidirectional_stream_error_mapper,
            request_options=request_options,
        )

    async def invoke_web_search(
        self,
        web_search_id: str,
        *,
        body: WebSearchInvokeRequest | WebSearchInvokeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InvokeWebSearchOutput, InvokeWebSearchErrorBody]:
        """Searches the web and returns a ranked list of results. Each result includes a text extract from the page. You
        can filter the results by domain and by publication date. To use this operation, you must have the
        bedrock-agentcore:InvokeWebSearch permission on the resource
        arn:${Partition}:bedrock-agentcore:${Region}:aws:tool/web-search.v1.

        Args:
            web_search_id: The identifier of the web search tool to invoke. The Amazon Web Services-managed web search
                tool is web-search.v1.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/web-search/{webSearchId}/invoke"),
            path_params=[param[str]("webSearchId", web_search_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WebSearchInvokeRequest | WebSearchInvokeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InvokeWebSearchOutput],
            error_mapper=invoke_web_search_error_mapper,
            request_options=request_options,
        )

    async def list_actors(
        self,
        memory_id: str,
        *,
        body: MemoriesActorsRequest | MemoriesActorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListActorsOutput, ListActorsErrorBody]:
        """Lists all actors in an AgentCore Memory resource. We recommend using pagination to ensure that the operation
        returns quickly and successfully. To use this operation, you must have the bedrock-agentcore:ListActors
        permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource for which to list actors.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/actors"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesActorsRequest | MemoriesActorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListActorsOutput],
            error_mapper=list_actors_error_mapper,
            request_options=request_options,
        )

    async def list_agent_runtime_versions_by_capacity_provider(
        self,
        capacity_provider_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListAgentRuntimeVersionsByCapacityProviderOutput, ListAgentRuntimeVersionsByCapacityProviderErrorBody
    ]:
        """Lists the agent runtime versions that are associated with a capacity provider. Use this operation to identify
        the runtimes you must disassociate before you can delete the capacity provider. Results are paginated; use the
        nextToken parameter to retrieve additional results.

        Args:
            capacity_provider_id: The unique identifier of the capacity provider.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/capacity-providers/{capacityProviderId}/runtime-versions"
            ),
            path_params=[param[str]("capacityProviderId", capacity_provider_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAgentRuntimeVersionsByCapacityProviderOutput],
            error_mapper=list_agent_runtime_versions_by_capacity_provider_error_mapper,
            request_options=request_options,
        )

    async def list_automated_reasoning_policy_test_results(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAutomatedReasoningPolicyTestResultsResponse, ListAutomatedReasoningPolicyTestResultsErrorBody]:
        """Lists test results for an Automated Reasoning policy, showing how the policy performed against various test
        scenarios and validation checks.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose test results you want to
                list.
            build_workflow_id: The unique identifier of the build workflow whose test results you want to list.
            next_token: A pagination token from a previous request to continue listing test results from where the
                previous request left off.
            max_results: The maximum number of test results to return in a single response. Valid range is 1-100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-results"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAutomatedReasoningPolicyTestResultsResponse],
            error_mapper=list_automated_reasoning_policy_test_results_error_mapper,
            request_options=request_options,
        )

    async def list_data_automation_library_entities(
        self,
        library_arn: str,
        entity_type: EntityTypeOrStr,
        *,
        body: (
            DataAutomationLibrariesEntityTypeEntitiesRequest
            | DataAutomationLibrariesEntityTypeEntitiesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataAutomationLibraryEntitiesResponse, ListDataAutomationLibraryEntitiesErrorBody]:
        """Lists all stored entities in the library

        Args:
            library_arn: ARN generated at the server side when a DataAutomationLibrary is created
            entity_type: The entity type for which the entity list is requested
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_blueprints_api(
                "/data-automation-libraries/{libraryArn}/entityType/{entityType}/entities/"
            ),
            path_params=[param[str]("libraryArn", library_arn), param[EntityTypeOrStr]("entityType", entity_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataAutomationLibrariesEntityTypeEntitiesRequest
                    | DataAutomationLibrariesEntityTypeEntitiesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataAutomationLibraryEntitiesResponse],
            error_mapper=list_data_automation_library_entities_error_mapper,
            request_options=request_options,
        )

    async def list_foundation_model_agreement_offers(
        self,
        model_id: str,
        *,
        offer_type: OfferTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFoundationModelAgreementOffersResponse, ListFoundationModelAgreementOffersErrorBody]:
        """Get the offers associated with the specified model.

        Args:
            model_id: Model Id of the foundation model.
            offer_type: Type of offer associated with the model.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/list-foundation-model-agreement-offers/{modelId}"
            ),
            path_params=[param[str]("modelId", model_id)],
            query_params=[param[OfferTypeOrStr | None]("offerType", offer_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFoundationModelAgreementOffersResponse],
            error_mapper=list_foundation_model_agreement_offers_error_mapper,
            request_options=request_options,
        )

    async def list_memory_extraction_jobs(
        self,
        memory_id: str,
        *,
        body: MemoriesExtractionJobsRequest | MemoriesExtractionJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMemoryExtractionJobsOutput, ListMemoryExtractionJobsErrorBody]:
        """Lists all long-term memory extraction jobs that are eligible to be started with optional filtering. To use
        this operation, you must have the bedrock-agentcore:ListMemoryExtractionJobs permission.

        Args:
            memory_id: The unique identifier of the memory to list extraction jobs for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/extractionJobs"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesExtractionJobsRequest | MemoriesExtractionJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMemoryExtractionJobsOutput],
            error_mapper=list_memory_extraction_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_model_invocation_jobs(
        self,
        *,
        submit_time_after: RFC3339DateTime | None = None,
        submit_time_before: RFC3339DateTime | None = None,
        status_equals: StatusEqualsAmazonBedrockOperationsApiOrStr | None = None,
        name_contains: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        sort_by: SortByOrStr | None = None,
        sort_order: SortOrderOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListModelInvocationJobsResponse, ListModelInvocationJobsErrorBody]:
        """Lists all batch inference jobs in the account. For more information, see View details about a batch inference
        job.

        Args:
            submit_time_after: Specify a time to filter for batch inference jobs that were submitted after the time you
                specify.
            submit_time_before: Specify a time to filter for batch inference jobs that were submitted before the time
                you specify.
            status_equals: Specify a status to filter for batch inference jobs whose statuses match the string you
                specify. The following statuses are possible: Submitted – This job has been submitted to a queue for
                validation. Validating – This job is being validated for the requirements described in Format and upload
                your batch inference data. The criteria include the following: Your IAM service role has access to the
                Amazon S3 buckets containing your files. Your files are .jsonl files and each individual record is a
                JSON object in the correct format. Note that validation doesn't check if the modelInput value matches
            name_contains: Specify a string to filter for batch inference jobs whose names contain the string.
            max_results: The maximum number of results to return. If there are more results than the number that you
                specify, a nextToken value is returned. Use the nextToken in a request to return the next batch of
                results.
            next_token: If there were more results than the value you specified in the maxResults field in a previous
                ListModelInvocationJobs request, the response would have returned a nextToken value. To see the next
                batch of results, send the nextToken value in another request.
            sort_by: An attribute by which to sort the results.
            sort_order: Specifies whether to sort the results by ascending or descending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/model-invocation-jobs"
            ),
            query_params=[
                param[RFC3339DateTime | None]("submitTimeAfter", submit_time_after),
                param[RFC3339DateTime | None]("submitTimeBefore", submit_time_before),
                param[StatusEqualsAmazonBedrockOperationsApiOrStr | None]("statusEquals", status_equals),
                param[str | None]("nameContains", name_contains),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[SortByOrStr | None]("sortBy", sort_by),
                param[SortOrderOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListModelInvocationJobsResponse],
            error_mapper=list_model_invocation_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_payment_connectors(
        self,
        payment_manager_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPaymentConnectorsResponse, ListPaymentConnectorsErrorBody]:
        """Lists all payment connectors for a specified payment manager.

        Args:
            payment_manager_id: The unique identifier of the payment manager whose connectors to list.
            max_results: The maximum number of results to return in the response. If the total number of results is
                greater than this value, use the token returned in the response in the nextToken field when making
                another request to return the next batch of results.
            next_token: If the total number of results is greater than the maxResults value provided in the request,
                enter the token returned in the nextToken field in the response in this field to return the next batch
                of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors-list"
            ),
            path_params=[param[str]("paymentManagerId", payment_manager_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPaymentConnectorsResponse],
            error_mapper=list_payment_connectors_error_mapper,
            request_options=request_options,
        )

    async def list_policy_engine_summaries(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyEngineSummariesResponse, ListPolicyEngineSummariesErrorBody]:
        """Retrieves a paginated list of metadata-only policy engine summaries without decrypting customer content. This
        lightweight read operation returns resource identifiers, status, and timestamps for each policy engine, but does
        not include descriptions or status reasons. Because this operation does not require access to the customer's KMS
        key, it is suitable for resource discovery, inventory, and integration scenarios where only metadata is needed.

        Args:
            next_token: A pagination token returned from a previous ListPolicyEngineSummaries call. Use this token to
                retrieve the next page of results when the response is paginated.
            max_results: The maximum number of policy engine summaries to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/policy-engine-summaries"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyEngineSummariesResponse],
            error_mapper=list_policy_engine_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_policy_generation_assets(
        self,
        policy_generation_id: str,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGenerationAssetsResponse, ListPolicyGenerationAssetsErrorBody]:
        """Retrieves a list of generated policy assets from a policy generation request within the AgentCore Policy
        system. This operation returns the actual Dogwood policies and related artifacts produced by the AI-powered
        policy generation process, allowing users to review and select from multiple generated policy options.

        Args:
            policy_generation_id: The unique identifier of the policy generation request whose assets are to be
                retrieved. This must be a valid generation ID from a previous StartPolicyGeneration call that has
                completed processing.
            policy_engine_id: The unique identifier of the policy engine associated with the policy generation request.
                This provides the context for the generation operation and ensures assets are retrieved from the correct
                policy engine.
            next_token: A pagination token returned from a previous ListPolicyGenerationAssets call. Use this token to
                retrieve the next page of assets when the response is paginated due to large numbers of generated policy
                options.
            max_results: The maximum number of policy generation assets to return in a single response. If not
                specified, the default is 10 assets per page, with a maximum of 100 per page. This helps control
                response size when dealing with policy generations that produce many alternative policy options.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generations/{policyGenerationId}/assets"
            ),
            path_params=[
                param[str]("policyGenerationId", policy_generation_id),
                param[str]("policyEngineId", policy_engine_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyGenerationAssetsResponse],
            error_mapper=list_policy_generation_assets_error_mapper,
            request_options=request_options,
        )

    async def list_policy_generation_summaries(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyGenerationSummariesResponse, ListPolicyGenerationSummariesErrorBody]:
        """Retrieves a paginated list of metadata-only policy generation summaries within a policy engine without
        decrypting customer content. This lightweight read operation returns resource identifiers, status, timestamps,
        and findings for each policy generation, but does not include status reasons. Because this operation does not
        require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration
        scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy generation summaries to retrieve.
            next_token: A pagination token returned from a previous ListPolicyGenerationSummaries call. Use this token
                to retrieve the next page of results when the response is paginated.
            max_results: The maximum number of policy generation summaries to return in a single response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-generation-summaries"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyGenerationSummariesResponse],
            error_mapper=list_policy_generation_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_policy_summaries(
        self,
        policy_engine_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        target_resource_scope: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicySummariesResponse, ListPolicySummariesErrorBody]:
        """Retrieves a paginated list of metadata-only policy summaries within a policy engine without decrypting
        customer content. This lightweight read operation returns resource identifiers, status, and timestamps for each
        policy, but does not include policy definitions, descriptions, or status reasons. Because this operation does
        not require access to the customer's KMS key, it is suitable for resource discovery, inventory, and integration
        scenarios where only metadata is needed.

        Args:
            policy_engine_id: The identifier of the policy engine whose policy summaries to retrieve.
            next_token: A pagination token returned from a previous ListPolicySummaries call. Use this token to retrieve
                the next page of results when the response is paginated.
            max_results: The maximum number of policy summaries to return in a single response.
            target_resource_scope: Optional filter to list policy summaries that apply to a specific resource scope or
                resource type. This helps narrow down results to those relevant for particular Amazon Web Services
                resources, agent tools, or operational contexts within the policy engine ecosystem.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/policy-engines/{policyEngineId}/policy-summaries"
            ),
            path_params=[param[str]("policyEngineId", policy_engine_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("targetResourceScope", target_resource_scope),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicySummariesResponse],
            error_mapper=list_policy_summaries_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        *,
        body: (
            ListTagsForResourceRequestListTagsForResource | ListTagsForResourceRequestListTagsForResourceDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """List the tags associated with the specified resource. For more information, see Tagging resources in the
        Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/listTagsForResource"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListTagsForResourceRequestListTagsForResource | ListTagsForResourceRequestListTagsForResourceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_amazon_bedrock_operations_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BedrockAgentListTagsForResourceResponse, ListTagsForResourceAmazonBedrockOperationsApiErrorBody]:
        """List all the tags for the resource you specify.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource for which to list tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BedrockAgentListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_amazon_bedrock_operations_api_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_amazon_bedrock_operations_api_post(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceAmazonBedrockOperationsApiPostErrorBody]:
        """List tags for an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_amazon_bedrock_operations_api_post_error_mapper,
            request_options=request_options,
        )

    async def optimize_prompt(
        self,
        *,
        body: OptimizePromptRequest | OptimizePromptRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[OptimizePromptResponse, OptimizePromptErrorBody]:
        """Optimizes a prompt for the task that you specify. For more information, see Optimize a prompt in the Amazon
        Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/optimize-prompt"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OptimizePromptRequest | OptimizePromptRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[OptimizePromptResponse],
            error_mapper=optimize_prompt_error_mapper,
            request_options=request_options,
        )

    async def put_account_data_retention(
        self,
        *,
        body: DataRetentionRequest | DataRetentionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutAccountDataRetentionResponse, PutAccountDataRetentionErrorBody]:
        """Sets the account-wide data retention mode for Amazon Bedrock.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/data-retention"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataRetentionRequest | DataRetentionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutAccountDataRetentionResponse],
            error_mapper=put_account_data_retention_error_mapper,
            request_options=request_options,
        )

    async def put_use_case_for_model_access(
        self,
        *,
        body: UseCaseForModelAccessRequest | UseCaseForModelAccessRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutUseCaseForModelAccessErrorBody]:
        """Put usecase for model access.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/use-case-for-model-access"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UseCaseForModelAccessRequest | UseCaseForModelAccessRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_use_case_for_model_access_error_mapper,
            request_options=request_options,
        )

    async def register_marketplace_model_endpoint(
        self,
        endpoint_identifier: str,
        *,
        body: (
            MarketplaceModelEndpointsRegistrationRequest | MarketplaceModelEndpointsRegistrationRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterMarketplaceModelEndpointResponse, RegisterMarketplaceModelEndpointErrorBody]:
        """Registers an existing Amazon SageMaker endpoint with Amazon Bedrock Marketplace, allowing it to be used with
        Amazon Bedrock APIs.

        Args:
            endpoint_identifier: The ARN of the Amazon SageMaker endpoint you want to register with Amazon Bedrock
                Marketplace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/marketplace-model/endpoints/{endpointIdentifier}/registration"
            ),
            path_params=[param[str]("endpointIdentifier", endpoint_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MarketplaceModelEndpointsRegistrationRequest | MarketplaceModelEndpointsRegistrationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterMarketplaceModelEndpointResponse],
            error_mapper=register_marketplace_model_endpoint_error_mapper,
            request_options=request_options,
        )

    async def rerank(
        self,
        *,
        body: RerankRequest | RerankRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RerankResponse, RerankErrorBody]:
        """Reranks the relevance of sources based on queries. For more information, see Improve the relevance of query
        responses with a reranker model.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/rerank"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RerankRequest | RerankRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RerankResponse],
            error_mapper=rerank_error_mapper,
            request_options=request_options,
        )

    async def retrieve(
        self,
        knowledge_base_id: str,
        *,
        body: KnowledgebasesRetrieveRequest | KnowledgebasesRetrieveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RetrieveResponse, RetrieveErrorBody]:
        """Queries a knowledge base and retrieves information from it.

        Args:
            knowledge_base_id: The unique identifier of the knowledge base to query.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/knowledgebases/{knowledgeBaseId}/retrieve"),
            path_params=[param[str]("knowledgeBaseId", knowledge_base_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[KnowledgebasesRetrieveRequest | KnowledgebasesRetrieveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RetrieveResponse],
            error_mapper=retrieve_error_mapper,
            request_options=request_options,
        )

    async def retrieve_and_generate(
        self,
        *,
        body: RetrieveAndGenerateRequest | RetrieveAndGenerateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RetrieveAndGenerateResponse, RetrieveAndGenerateErrorBody]:
        """Queries a knowledge base and generates responses based on the retrieved results and using the specified
        foundation model or inference profile. The response only cites sources that are relevant to the query. This API
        cannot be used with managed knowledge bases. Use AgenticRetrieveStream or Retrieve with managed knowledge bases.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/retrieveAndGenerate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetrieveAndGenerateRequest | RetrieveAndGenerateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RetrieveAndGenerateResponse],
            error_mapper=retrieve_and_generate_error_mapper,
            request_options=request_options,
        )

    async def retrieve_and_generate_stream(
        self,
        *,
        body: RetrieveAndGenerateStreamRequest | RetrieveAndGenerateStreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RetrieveAndGenerateStreamResponse, RetrieveAndGenerateStreamErrorBody]:
        """Queries a knowledge base and generates responses based on the retrieved results, with output in streaming
        format. This API cannot be used with managed knowledge bases. Use AgenticRetrieveStream or Retrieve with managed
        knowledge bases. The CLI doesn't support streaming operations in Amazon Bedrock, including
        InvokeModelWithResponseStream. This operation requires permission for the bedrock:RetrieveAndGenerate action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/retrieveAndGenerateStream"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RetrieveAndGenerateStreamRequest | RetrieveAndGenerateStreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RetrieveAndGenerateStreamResponse],
            error_mapper=retrieve_and_generate_stream_error_mapper,
            request_options=request_options,
        )

    async def retrieve_memory_records(
        self,
        memory_id: str,
        *,
        body: MemoriesRetrieveRequest | MemoriesRetrieveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RetrieveMemoryRecordsOutput, RetrieveMemoryRecordsErrorBody]:
        """Searches for and retrieves memory records from an AgentCore Memory resource based on specified search
        criteria. We recommend using pagination to ensure that the operation returns quickly and successfully. To use
        this operation, you must have the bedrock-agentcore:RetrieveMemoryRecords permission.

        Args:
            memory_id: The identifier of the AgentCore Memory resource from which to retrieve memory records.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/retrieve"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesRetrieveRequest | MemoriesRetrieveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RetrieveMemoryRecordsOutput],
            error_mapper=retrieve_memory_records_error_mapper,
            request_options=request_options,
        )

    async def rotate_payment_connector_credentials(
        self,
        payment_manager_id: str,
        payment_connector_id: str,
        *,
        body: (
            PaymentsManagersConnectorsRotateCredentialsRequest
            | PaymentsManagersConnectorsRotateCredentialsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RotatePaymentConnectorCredentialsResponse, RotatePaymentConnectorCredentialsErrorBody]:
        """Replaces the service-managed credentials of a payment connector with newly issued credentials. Use this
        operation only for payment connectors with a provisionMode of QUICK_CREATE. For payment connectors with a
        provisionMode of MANUAL, call UpdatePaymentCredentialProvider instead after rotating credentials with the
        payment provider directly. The rotation finishes before the response is returned, and only one rotation runs at
        a time for a given payment connector. When it succeeds, the new credential is in effect and the payment
        connector stays in the READY state. When it fails, an error is returned, the payment connector and its existing
        credential are left unchanged, and you can retry the request. Rotation replaces the credential on the
        connector's credential provider, so every payment connector that uses that provider is affected. Replace any
        copy of the previous credential that you use outside AgentCore.

        Args:
            payment_manager_id: The unique identifier of the parent payment manager.
            payment_connector_id: The unique identifier of the payment connector whose credentials you want to rotate.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}/rotate-credentials"
            ),
            path_params=[
                param[str]("paymentManagerId", payment_manager_id),
                param[str]("paymentConnectorId", payment_connector_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    PaymentsManagersConnectorsRotateCredentialsRequest
                    | PaymentsManagersConnectorsRotateCredentialsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RotatePaymentConnectorCredentialsResponse],
            error_mapper=rotate_payment_connector_credentials_error_mapper,
            request_options=request_options,
        )

    async def save_browser_session_profile(
        self,
        profile_identifier: str,
        *,
        x_amzn_trace_id: str | None = None,
        traceparent: str | None = None,
        body: BrowserProfilesSaveRequest | BrowserProfilesSaveRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SaveBrowserSessionProfileResponse, SaveBrowserSessionProfileErrorBody]:
        """Saves the current state of a browser session as a reusable profile in Amazon Bedrock AgentCore. A browser
        profile captures persistent browser data such as cookies and local storage from an active session, enabling you
        to reuse this data in future browser sessions. To save a browser session profile, you must specify the profile
        identifier, browser identifier, and session ID. The session must be active when saving the profile. Once saved,
        the profile can be used with the StartBrowserSession operation to initialize new sessions with the stored
        browser state. Browser profiles are useful for scenarios that require persistent authentication, maintaining
        user preferences across sessions, or continuing tasks that depend on previously stored browser data. The
        following operations are related to SaveBrowserSessionProfile: StartBrowserSession GetBrowserSession

        Args:
            profile_identifier: The unique identifier for the browser profile. This identifier is used to reference the
                profile when starting new browser sessions. The identifier must follow the pattern of an alphanumeric
                name (up to 48 characters) followed by a hyphen and a 10-character alphanumeric suffix.
            x_amzn_trace_id: The trace identifier for request tracking.
            traceparent: The parent trace information for distributed tracing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/browser-profiles/{profileIdentifier}/save"),
            path_params=[param[str]("profileIdentifier", profile_identifier)],
            headers=[
                param[str | None]("X-Amzn-Trace-Id", x_amzn_trace_id),
                param[str | None]("traceparent", traceparent),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[BrowserProfilesSaveRequest | BrowserProfilesSaveRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SaveBrowserSessionProfileResponse],
            error_mapper=save_browser_session_profile_error_mapper,
            request_options=request_options,
        )

    async def search_registry_records(
        self,
        *,
        body: RegistryRecordsSearchRequest | RegistryRecordsSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchRegistryRecordsResponse, SearchRegistryRecordsErrorBody]:
        """Searches for registry records using semantic, lexical, or hybrid queries. Returns metadata for matching
        records ordered by relevance within the specified registry.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/registry-records/search"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistryRecordsSearchRequest | RegistryRecordsSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchRegistryRecordsResponse],
            error_mapper=search_registry_records_error_mapper,
            request_options=request_options,
        )

    async def start_automated_reasoning_policy_build_workflow(
        self,
        policy_arn: str,
        build_workflow_type: BuildWorkflowTypeAmazonBedrockOperationsApiOrStr,
        *,
        x_amz_client_token: str | None = None,
        body: (
            AutomatedReasoningPolicyBuildWorkflowSource | AutomatedReasoningPolicyBuildWorkflowSourceDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        StartAutomatedReasoningPolicyBuildWorkflowResponse, StartAutomatedReasoningPolicyBuildWorkflowErrorBody
    ]:
        """Starts a new build workflow for an Automated Reasoning policy. This initiates the process of analyzing source
        documents and generating policy rules, variables, and types.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy for which to start the build
                workflow.
            build_workflow_type: The type of build workflow to start (e.g., DOCUMENT_INGESTION for processing new
                documents, POLICY_REPAIR for fixing existing policies).
            x_amz_client_token: A unique, case-sensitive identifier to ensure that the operation completes no more than
                once. If this token matches a previous request, Amazon Bedrock ignores the request but doesn't return an
                error.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowType}/start"
            ),
            path_params=[
                param[str]("policyArn", policy_arn),
                param[BuildWorkflowTypeAmazonBedrockOperationsApiOrStr]("buildWorkflowType", build_workflow_type),
            ],
            headers=[
                param[str | None]("x-amz-client-token", x_amz_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                AutomatedReasoningPolicyBuildWorkflowSource | AutomatedReasoningPolicyBuildWorkflowSourceDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAutomatedReasoningPolicyBuildWorkflowResponse],
            error_mapper=start_automated_reasoning_policy_build_workflow_error_mapper,
            request_options=request_options,
        )

    async def start_automated_reasoning_policy_test_workflow(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest
            | AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        StartAutomatedReasoningPolicyTestWorkflowResponse, StartAutomatedReasoningPolicyTestWorkflowErrorBody
    ]:
        """Initiates a test workflow to validate Automated Reasoning policy tests. The workflow executes the specified
        tests against the policy and generates validation results.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy to test.
            build_workflow_id: The build workflow identifier. The build workflow must show a COMPLETED status before
                running tests.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-workflows"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest
                    | AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAutomatedReasoningPolicyTestWorkflowResponse],
            error_mapper=start_automated_reasoning_policy_test_workflow_error_mapper,
            request_options=request_options,
        )

    async def start_memory_extraction_job(
        self,
        memory_id: str,
        *,
        body: MemoriesExtractionJobsStartRequest | MemoriesExtractionJobsStartRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMemoryExtractionJobOutput, StartMemoryExtractionJobErrorBody]:
        """Starts a memory extraction job that processes events that failed extraction previously in an AgentCore Memory
        resource and produces structured memory records. When earlier extraction attempts have left events unprocessed,
        this job will pick up and extract those as well. To use this operation, you must have the
        bedrock-agentcore:StartMemoryExtractionJob permission.

        Args:
            memory_id: The unique identifier of the memory for which to start extraction jobs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/memories/{memoryId}/extractionJobs/start"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesExtractionJobsStartRequest | MemoriesExtractionJobsStartRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartMemoryExtractionJobOutput],
            error_mapper=start_memory_extraction_job_error_mapper,
            request_options=request_options,
        )

    async def stop_runtime_session(
        self,
        agent_runtime_arn: str,
        x_amzn_bedrock_agent_core_runtime_session_id: str,
        *,
        qualifier: str | None = None,
        body: RuntimesStopruntimesessionRequest | RuntimesStopruntimesessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StopRuntimeSessionResponse, StopRuntimeSessionErrorBody]:
        """Stops a session that is running in an running AgentCore Runtime agent.

        Args:
            agent_runtime_arn: The ARN of the agent that contains the session that you want to stop.
            x_amzn_bedrock_agent_core_runtime_session_id: The ID of the session that you want to stop.
            qualifier: Optional qualifier to specify an agent alias, such as prodcode&gt; or dev. If you don't provide a
                value, the DEFAULT alias is used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/runtimes/{agentRuntimeArn}/stopruntimesession"),
            path_params=[param[str]("agentRuntimeArn", agent_runtime_arn)],
            query_params=[param[str | None]("qualifier", qualifier)],
            headers=[
                param[str]("X-Amzn-Bedrock-AgentCore-Runtime-Session-Id", x_amzn_bedrock_agent_core_runtime_session_id),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[RuntimesStopruntimesessionRequest | RuntimesStopruntimesessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopRuntimeSessionResponse],
            error_mapper=stop_runtime_session_error_mapper,
            request_options=request_options,
        )

    async def submit_registry_record_for_approval(
        self, registry_id: str, record_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SubmitRegistryRecordForApprovalResponse, SubmitRegistryRecordForApprovalErrorBody]:
        """Submits a registry record for approval. This transitions the record from DRAFT status to PENDING_APPROVAL
        status. If the registry has auto-approval enabled, the record is automatically approved.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to submit for approval. You can specify either the Amazon
                Resource Name (ARN) or the ID of the record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}/submit-for-approval"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SubmitRegistryRecordForApprovalResponse],
            error_mapper=submit_registry_record_for_approval_error_mapper,
            request_options=request_options,
        )

    async def synchronize_gateway_targets(
        self,
        gateway_identifier: str,
        *,
        body: GatewaysSynchronizeTargetsRequest | GatewaysSynchronizeTargetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SynchronizeGatewayTargetsResponse, SynchronizeGatewayTargetsErrorBody]:
        """Synchronizes the gateway targets by fetching the latest tool definitions from the target endpoints. You
        cannot synchronize a target that is in a pending authorization state (CREATE_PENDING_AUTH, UPDATE_PENDING_AUTH,
        or SYNCHRONIZE_PENDING_AUTH). Wait for the authorization to complete or fail before synchronizing. You cannot
        synchronize a target that has a static tool schema (mcpToolSchema) configured. Remove the static schema through
        an UpdateGatewayTarget call to enable dynamic tool synchronization.

        Args:
            gateway_identifier: The gateway Identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/gateways/{gatewayIdentifier}/synchronizeTargets"
            ),
            path_params=[param[str]("gatewayIdentifier", gateway_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GatewaysSynchronizeTargetsRequest | GatewaysSynchronizeTargetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SynchronizeGatewayTargetsResponse],
            error_mapper=synchronize_gateway_targets_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        *,
        body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Associate tags with a resource. For more information, see Tagging resources in the Amazon Bedrock User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/tagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_amazon_bedrock_operations_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAmazonBedrockOperationsApiErrorBody]:
        """Associate tags with a resource. For more information, see Tagging resources in the Amazon Bedrock User Guide.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_amazon_bedrock_operations_api_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_amazon_bedrock_operations_api_variant_dygmkn(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody]:
        """Tag an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_amazon_bedrock_operations_api_variant_dygmkn_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self,
        *,
        body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Remove one or more tags from a resource. For more information, see Tagging resources in the Amazon Bedrock
        User Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api("/untagResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_amazon_bedrock_operations_api(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceAmazonBedrockOperationsApiErrorBody]:
        """Remove tags from a resource.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the resource from which to remove tags.
            tag_keys: A list of keys of the tags to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_bedrock_actiongroups_api("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_amazon_bedrock_operations_api_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_amazon_bedrock_operations_api_post(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceAmazonBedrockOperationsApiPostErrorBody]:
        """Untag an Amazon Bedrock Data Automation resource

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_amazon_bedrock_operations_api("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_amazon_bedrock_operations_api_post_error_mapper,
            request_options=request_options,
        )

    async def update_automated_reasoning_policy_annotations(
        self,
        policy_arn: str,
        build_workflow_id: str,
        *,
        body: (
            AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest
            | AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        UpdateAutomatedReasoningPolicyAnnotationsResponse, UpdateAutomatedReasoningPolicyAnnotationsErrorBody
    ]:
        """Updates the annotations for an Automated Reasoning policy build workflow. This allows you to modify extracted
        rules, variables, and types before finalizing the policy.

        Args:
            policy_arn: The Amazon Resource Name (ARN) of the Automated Reasoning policy whose annotations you want to
                update.
            build_workflow_id: The unique identifier of the build workflow whose annotations you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_advanced_prompt_optimization_jobs_api(
                "/automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/annotations"
            ),
            path_params=[param[str]("policyArn", policy_arn), param[str]("buildWorkflowId", build_workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest
                    | AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateAutomatedReasoningPolicyAnnotationsResponse],
            error_mapper=update_automated_reasoning_policy_annotations_error_mapper,
            request_options=request_options,
        )

    async def update_memory(
        self,
        memory_id: str,
        *,
        body: MemoriesUpdateRequest | MemoriesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateMemoryOutput, UpdateMemoryErrorBody]:
        """Update an Amazon Bedrock AgentCore Memory resource memory.

        Args:
            memory_id: The unique identifier of the memory to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api("/memories/{memoryId}/update"),
            path_params=[param[str]("memoryId", memory_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MemoriesUpdateRequest | MemoriesUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateMemoryOutput],
            error_mapper=update_memory_error_mapper,
            request_options=request_options,
        )

    async def update_registry_record_status(
        self,
        registry_id: str,
        record_id: str,
        *,
        body: RegistriesRecordsStatusRequest | RegistriesRecordsStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRegistryRecordStatusResponse, UpdateRegistryRecordStatusErrorBody]:
        """Updates the status of a registry record. Use this operation to approve, reject, or deprecate a registry
        record.

        Args:
            registry_id: The identifier of the registry containing the record. You can specify either the Amazon
                Resource Name (ARN) or the ID of the registry.
            record_id: The identifier of the registry record to update the status for. You can specify either the Amazon
                Resource Name (ARN) or the ID of the record.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_bedrock_browser_profiles_api(
                "/registries/{registryId}/records/{recordId}/status"
            ),
            path_params=[param[str]("registryId", registry_id), param[str]("recordId", record_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RegistriesRecordsStatusRequest | RegistriesRecordsStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRegistryRecordStatusResponse],
            error_mapper=update_registry_record_status_error_mapper,
            request_options=request_options,
        )
