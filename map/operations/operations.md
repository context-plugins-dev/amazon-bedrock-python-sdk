<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_bedrock/apis/operations.py` · 85 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.agentic_retrieve_stream

- **Route**: `POST /agenticRetrieveStream`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def agentic_retrieve_stream(*, body: AgenticRetrieveStreamRequest | AgenticRetrieveStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AgenticRetrieveStreamResponse`
- **Returns (raw)**: `ApiResult[AgenticRetrieveStreamResponse, AgenticRetrieveStreamErrorBody]`
- **Error**: `AgenticRetrieveStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgenticRetrieveStreamRequest` | `amazon_bedrock/models/agentic_retrieve_stream_request.py` |
| `AgenticRetrieveStreamRequestDict` | `amazon_bedrock/models/agentic_retrieve_stream_request.py` |
| `AgenticRetrieveStreamResponse` | `amazon_bedrock/models/agentic_retrieve_stream_response.py` |
| `AgenticRetrieveStreamErrorBody` | `amazon_bedrock/errors/agentic_retrieve_stream_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.operations.apply_guardrail

- **Route**: `POST /guardrail/{guardrailIdentifier}/version/{guardrailVersion}/apply`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def apply_guardrail(guardrail_identifier: str, guardrail_version: str, *, body: GuardrailVersionApplyRequest | GuardrailVersionApplyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `guardrail_identifier`, `guardrail_version`
- **Params**: `guardrail_identifier` — path `guardrailIdentifier` · `guardrail_version` — path `guardrailVersion` · `body` — JSON body
- **Returns (parsed)**: `ApplyGuardrailResponse`
- **Returns (raw)**: `ApiResult[ApplyGuardrailResponse, ApplyGuardrailErrorBody]`
- **Error**: `ApplyGuardrailErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GuardrailVersionApplyRequest` | `amazon_bedrock/models/guardrail_version_apply_request.py` |
| `GuardrailVersionApplyRequestDict` | `amazon_bedrock/models/guardrail_version_apply_request.py` |
| `ApplyGuardrailResponse` | `amazon_bedrock/models/apply_guardrail_response.py` |
| `ApplyGuardrailErrorBody` | `amazon_bedrock/errors/apply_guardrail_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

### client.operations.cancel_automated_reasoning_policy_build_workflow

- **Route**: `POST /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/cancel`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def cancel_automated_reasoning_policy_build_workflow(policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelAutomatedReasoningPolicyBuildWorkflowErrorBody]`
- **Error**: `CancelAutomatedReasoningPolicyBuildWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelAutomatedReasoningPolicyBuildWorkflowErrorBody` | `amazon_bedrock/errors/cancel_automated_reasoning_policy_build_workflow_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.check_ingested_document_acl

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/check-ingested-document-acl`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def check_ingested_document_acl(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest | KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `CheckIngestedDocumentAclResponse`
- **Returns (raw)**: `ApiResult[CheckIngestedDocumentAclResponse, CheckIngestedDocumentAclErrorBody]`
- **Error**: `CheckIngestedDocumentAclErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesCheckIngestedDocumentAclRequest` | `amazon_bedrock/models/knowledgebases_datasources_check_ingested_document_acl_request.py` |
| `KnowledgebasesDatasourcesCheckIngestedDocumentAclRequestDict` | `amazon_bedrock/models/knowledgebases_datasources_check_ingested_document_acl_request.py` |
| `CheckIngestedDocumentAclResponse` | `amazon_bedrock/models/check_ingested_document_acl_response.py` |
| `CheckIngestedDocumentAclErrorBody` | `amazon_bedrock/errors/check_ingested_document_acl_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.operations.copy_blueprint_stage

- **Route**: `PUT /blueprints/{blueprintArn}/copy-stage`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def copy_blueprint_stage(blueprint_arn: str, *, body: BlueprintsCopyStageRequest | BlueprintsCopyStageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `blueprint_arn`
- **Params**: `blueprint_arn` — path `blueprintArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CopyBlueprintStageErrorBody]`
- **Error**: `CopyBlueprintStageErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BlueprintsCopyStageRequest` | `amazon_bedrock/models/blueprints_copy_stage_request.py` |
| `BlueprintsCopyStageRequestDict` | `amazon_bedrock/models/blueprints_copy_stage_request.py` |
| `CopyBlueprintStageErrorBody` | `amazon_bedrock/errors/copy_blueprint_stage_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.count_tokens

- **Route**: `POST /model/{modelId}/count-tokens`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def count_tokens(model_id: str, *, body: ModelCountTokensRequest | ModelCountTokensRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_id`
- **Params**: `model_id` — path `modelId` · `body` — JSON body
- **Returns (parsed)**: `CountTokensResponse`
- **Returns (raw)**: `ApiResult[CountTokensResponse, CountTokensErrorBody]`
- **Error**: `CountTokensErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelCountTokensRequest` | `amazon_bedrock/models/model_count_tokens_request.py` |
| `ModelCountTokensRequestDict` | `amazon_bedrock/models/model_count_tokens_request.py` |
| `CountTokensResponse` | `amazon_bedrock/models/count_tokens_response.py` |
| `CountTokensErrorBody` | `amazon_bedrock/errors/count_tokens_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

### client.operations.create_automated_reasoning_policy_version

- **Route**: `POST /automated-reasoning-policies/{policyArn}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_automated_reasoning_policy_version(policy_arn: str, *, body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn` · `body` — JSON body
- **Returns (parsed)**: `CreateAutomatedReasoningPolicyVersionResponse`
- **Returns (raw)**: `ApiResult[CreateAutomatedReasoningPolicyVersionResponse, CreateAutomatedReasoningPolicyVersionErrorBody]`
- **Error**: `CreateAutomatedReasoningPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedReasoningPoliciesVersionsRequest` | `amazon_bedrock/models/automated_reasoning_policies_versions_request.py` |
| `AutomatedReasoningPoliciesVersionsRequestDict` | `amazon_bedrock/models/automated_reasoning_policies_versions_request.py` |
| `CreateAutomatedReasoningPolicyVersionResponse` | `amazon_bedrock/models/create_automated_reasoning_policy_version_response.py` |
| `CreateAutomatedReasoningPolicyVersionErrorBody` | `amazon_bedrock/errors/create_automated_reasoning_policy_version_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.create_foundation_model_agreement

- **Route**: `POST /create-foundation-model-agreement`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_foundation_model_agreement(*, body: CreateFoundationModelAgreementRequest | CreateFoundationModelAgreementRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateFoundationModelAgreementResponse`
- **Returns (raw)**: `ApiResult[CreateFoundationModelAgreementResponse, CreateFoundationModelAgreementErrorBody]`
- **Error**: `CreateFoundationModelAgreementErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateFoundationModelAgreementRequest` | `amazon_bedrock/models/create_foundation_model_agreement_request.py` |
| `CreateFoundationModelAgreementRequestDict` | `amazon_bedrock/models/create_foundation_model_agreement_request.py` |
| `CreateFoundationModelAgreementResponse` | `amazon_bedrock/models/create_foundation_model_agreement_response.py` |
| `CreateFoundationModelAgreementErrorBody` | `amazon_bedrock/errors/create_foundation_model_agreement_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.create_model_invocation_job

- **Route**: `POST /model-invocation-job`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_model_invocation_job(*, body: ModelInvocationJobRequest | ModelInvocationJobRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateModelInvocationJobResponse`
- **Returns (raw)**: `ApiResult[CreateModelInvocationJobResponse, CreateModelInvocationJobErrorBody]`
- **Error**: `CreateModelInvocationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelInvocationJobRequest` | `amazon_bedrock/models/model_invocation_job_request.py` |
| `ModelInvocationJobRequestDict` | `amazon_bedrock/models/model_invocation_job_request.py` |
| `CreateModelInvocationJobResponse` | `amazon_bedrock/models/create_model_invocation_job_response.py` |
| `CreateModelInvocationJobErrorBody` | `amazon_bedrock/errors/create_model_invocation_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.delete_foundation_model_agreement

- **Route**: `POST /delete-foundation-model-agreement`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_foundation_model_agreement(*, body: DeleteFoundationModelAgreementRequest | DeleteFoundationModelAgreementRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFoundationModelAgreementErrorBody]`
- **Error**: `DeleteFoundationModelAgreementErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFoundationModelAgreementRequest` | `amazon_bedrock/models/delete_foundation_model_agreement_request.py` |
| `DeleteFoundationModelAgreementRequestDict` | `amazon_bedrock/models/delete_foundation_model_agreement_request.py` |
| `DeleteFoundationModelAgreementErrorBody` | `amazon_bedrock/errors/delete_foundation_model_agreement_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.delete_memory

- **Route**: `DELETE /memories/{memoryId}/delete`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_memory(memory_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeleteMemoryOutput`
- **Returns (raw)**: `ApiResult[DeleteMemoryOutput, DeleteMemoryErrorBody]`
- **Error**: `DeleteMemoryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `BedrockAgentcoreControlThrottledException` [429] · `BedrockAgentcoreControlServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMemoryOutput` | `amazon_bedrock/models/delete_memory_output.py` |
| `DeleteMemoryErrorBody` | `amazon_bedrock/errors/delete_memory_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `BedrockAgentcoreControlThrottledException` | `amazon_bedrock/models/bedrock_agentcore_control_throttled_exception.py` |
| `BedrockAgentcoreControlServiceException` | `amazon_bedrock/models/bedrock_agentcore_control_service_exception.py` |

### client.operations.deregister_marketplace_model_endpoint

- **Route**: `DELETE /marketplace-model/endpoints/{endpointArn}/registration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def deregister_marketplace_model_endpoint(endpoint_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_arn`
- **Params**: `endpoint_arn` — path `endpointArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeregisterMarketplaceModelEndpointErrorBody]`
- **Error**: `DeregisterMarketplaceModelEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeregisterMarketplaceModelEndpointErrorBody` | `amazon_bedrock/errors/deregister_marketplace_model_endpoint_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

### client.operations.export_automated_reasoning_policy_version

- **Route**: `GET /automated-reasoning-policies/{policyArn}/export`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def export_automated_reasoning_policy_version(policy_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn`
- **Returns (parsed)**: `ExportAutomatedReasoningPolicyVersionResponse`
- **Returns (raw)**: `ApiResult[ExportAutomatedReasoningPolicyVersionResponse, ExportAutomatedReasoningPolicyVersionErrorBody]`
- **Error**: `ExportAutomatedReasoningPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExportAutomatedReasoningPolicyVersionResponse` | `amazon_bedrock/models/export_automated_reasoning_policy_version_response.py` |
| `ExportAutomatedReasoningPolicyVersionErrorBody` | `amazon_bedrock/errors/export_automated_reasoning_policy_version_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.generate_query

- **Route**: `POST /generateQuery`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def generate_query(*, body: GenerateQueryRequest | GenerateQueryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GenerateQueryResponse`
- **Returns (raw)**: `ApiResult[GenerateQueryResponse, GenerateQueryErrorBody]`
- **Error**: `GenerateQueryErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GenerateQueryRequest` | `amazon_bedrock/models/generate_query_request.py` |
| `GenerateQueryRequestDict` | `amazon_bedrock/models/generate_query_request.py` |
| `GenerateQueryResponse` | `amazon_bedrock/models/generate_query_response.py` |
| `GenerateQueryErrorBody` | `amazon_bedrock/errors/generate_query_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.operations.get_account_data_retention

- **Route**: `GET /data-retention`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_account_data_retention(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetAccountDataRetentionResponse`
- **Returns (raw)**: `ApiResult[GetAccountDataRetentionResponse, GetAccountDataRetentionErrorBody]`
- **Error**: `GetAccountDataRetentionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAccountDataRetentionResponse` | `amazon_bedrock/models/get_account_data_retention_response.py` |
| `GetAccountDataRetentionErrorBody` | `amazon_bedrock/errors/get_account_data_retention_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_automated_reasoning_policy_annotations

- **Route**: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/annotations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_automated_reasoning_policy_annotations(policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId`
- **Returns (parsed)**: `GetAutomatedReasoningPolicyAnnotationsResponse`
- **Returns (raw)**: `ApiResult[GetAutomatedReasoningPolicyAnnotationsResponse, GetAutomatedReasoningPolicyAnnotationsErrorBody]`
- **Error**: `GetAutomatedReasoningPolicyAnnotationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAutomatedReasoningPolicyAnnotationsResponse` | `amazon_bedrock/models/get_automated_reasoning_policy_annotations_response.py` |
| `GetAutomatedReasoningPolicyAnnotationsErrorBody` | `amazon_bedrock/errors/get_automated_reasoning_policy_annotations_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_automated_reasoning_policy_build_workflow_result_assets

- **Route**: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/result-assets`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_automated_reasoning_policy_build_workflow_result_assets(policy_arn: str, build_workflow_id: str, asset_type: AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr, *, asset_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`, `asset_type`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId` · `asset_type` — query `assetType` · `asset_id` — query `assetId`
- **Returns (parsed)**: `GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse`
- **Returns (raw)**: `ApiResult[GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse, GetAutomatedReasoningPolicyBuildWorkflowResultAssetsErrorBody]`
- **Error**: `GetAutomatedReasoningPolicyBuildWorkflowResultAssetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AssetTypeGetAutomatedReasoningPolicyBuildWorkflowResultAssetsOrStr` | `amazon_bedrock/models/enums/asset_type_get_automated_reasoning_policy_build_workflow_result_assets.py` |
| `GetAutomatedReasoningPolicyBuildWorkflowResultAssetsResponse` | `amazon_bedrock/models/get_automated_reasoning_policy_build_workflow_result_assets_response.py` |
| `GetAutomatedReasoningPolicyBuildWorkflowResultAssetsErrorBody` | `amazon_bedrock/errors/get_automated_reasoning_policy_build_workflow_result_assets_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_automated_reasoning_policy_next_scenario

- **Route**: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/scenarios`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_automated_reasoning_policy_next_scenario(policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId`
- **Returns (parsed)**: `GetAutomatedReasoningPolicyNextScenarioResponse`
- **Returns (raw)**: `ApiResult[GetAutomatedReasoningPolicyNextScenarioResponse, GetAutomatedReasoningPolicyNextScenarioErrorBody]`
- **Error**: `GetAutomatedReasoningPolicyNextScenarioErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAutomatedReasoningPolicyNextScenarioResponse` | `amazon_bedrock/models/get_automated_reasoning_policy_next_scenario_response.py` |
| `GetAutomatedReasoningPolicyNextScenarioErrorBody` | `amazon_bedrock/errors/get_automated_reasoning_policy_next_scenario_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_automated_reasoning_policy_test_result

- **Route**: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-cases/{testCaseId}/test-results`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_automated_reasoning_policy_test_result(policy_arn: str, build_workflow_id: str, test_case_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`, `test_case_id`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId` · `test_case_id` — path `testCaseId`
- **Returns (parsed)**: `GetAutomatedReasoningPolicyTestResultResponse`
- **Returns (raw)**: `ApiResult[GetAutomatedReasoningPolicyTestResultResponse, GetAutomatedReasoningPolicyTestResultErrorBody]`
- **Error**: `GetAutomatedReasoningPolicyTestResultErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAutomatedReasoningPolicyTestResultResponse` | `amazon_bedrock/models/get_automated_reasoning_policy_test_result_response.py` |
| `GetAutomatedReasoningPolicyTestResultErrorBody` | `amazon_bedrock/errors/get_automated_reasoning_policy_test_result_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_blueprint_optimization_status

- **Route**: `POST /getBlueprintOptimizationStatus/{invocationArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def get_blueprint_optimization_status(invocation_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `invocation_arn`
- **Params**: `invocation_arn` — path `invocationArn`
- **Returns (parsed)**: `GetBlueprintOptimizationStatusResponse`
- **Returns (raw)**: `ApiResult[GetBlueprintOptimizationStatusResponse, GetBlueprintOptimizationStatusErrorBody]`
- **Error**: `GetBlueprintOptimizationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBlueprintOptimizationStatusResponse` | `amazon_bedrock/models/get_blueprint_optimization_status_response.py` |
| `GetBlueprintOptimizationStatusErrorBody` | `amazon_bedrock/errors/get_blueprint_optimization_status_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_data_automation_library_entity

- **Route**: `POST /data-automation-libraries/{libraryArn}/entityType/{entityType}/entities/{entityId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def get_data_automation_library_entity(library_arn: str, entity_type: EntityTypeOrStr, entity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `library_arn`, `entity_type`, `entity_id`
- **Params**: `library_arn` — path `libraryArn` · `entity_type` — path `entityType` · `entity_id` — path `entityId`
- **Returns (parsed)**: `GetDataAutomationLibraryEntityResponse`
- **Returns (raw)**: `ApiResult[GetDataAutomationLibraryEntityResponse, GetDataAutomationLibraryEntityErrorBody]`
- **Error**: `GetDataAutomationLibraryEntityErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeOrStr` | `amazon_bedrock/models/enums/entity_type.py` |
| `GetDataAutomationLibraryEntityResponse` | `amazon_bedrock/models/get_data_automation_library_entity_response.py` |
| `GetDataAutomationLibraryEntityErrorBody` | `amazon_bedrock/errors/get_data_automation_library_entity_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_data_automation_status

- **Route**: `POST /#GetDataAutomationStatus`
- **Auth**: `sigv4`
- **Server**: `secondary_amazon_bedrock_operations_api`
- **Signature**: `def get_data_automation_status(x_amz_target: XAmzTargetGetDataAutomationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDataAutomationStatusErrorBody]`
- **Error**: `GetDataAutomationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDataAutomationStatusOrStr` | `amazon_bedrock/models/enums/x_amz_target_get_data_automation_status.py` |
| `GetDataAutomationStatusErrorBody` | `amazon_bedrock/errors/get_data_automation_status_error.py` |

### client.operations.get_document_content

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/documents/{documentId}/content`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_document_content(knowledge_base_id: str, data_source_id: str, document_id: str, *, body: KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest | KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`, `document_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `document_id` — path `documentId` · `body` — JSON body
- **Returns (parsed)**: `GetDocumentContentResponse`
- **Returns (raw)**: `ApiResult[GetDocumentContentResponse, GetDocumentContentErrorBody]`
- **Error**: `GetDocumentContentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesDocumentsDocumentIdContentRequest` | `amazon_bedrock/models/knowledgebases_datasources_documents_document_id_content_request.py` |
| `KnowledgebasesDatasourcesDocumentsDocumentIdContentRequestDict` | `amazon_bedrock/models/knowledgebases_datasources_documents_document_id_content_request.py` |
| `GetDocumentContentResponse` | `amazon_bedrock/models/get_document_content_response.py` |
| `GetDocumentContentErrorBody` | `amazon_bedrock/errors/get_document_content_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.operations.get_execution_flow_snapshot

- **Route**: `GET /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/flowsnapshot`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_execution_flow_snapshot(flow_identifier: str, flow_alias_identifier: str, execution_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `flow_alias_identifier`, `execution_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_alias_identifier` — path `flowAliasIdentifier` · `execution_identifier` — path `executionIdentifier`
- **Returns (parsed)**: `GetExecutionFlowSnapshotResponse`
- **Returns (raw)**: `ApiResult[GetExecutionFlowSnapshotResponse, GetExecutionFlowSnapshotErrorBody]`
- **Error**: `GetExecutionFlowSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetExecutionFlowSnapshotResponse` | `amazon_bedrock/models/get_execution_flow_snapshot_response.py` |
| `GetExecutionFlowSnapshotErrorBody` | `amazon_bedrock/errors/get_execution_flow_snapshot_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.operations.get_foundation_model_availability

- **Route**: `GET /foundation-model-availability/{modelId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_foundation_model_availability(model_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_id`
- **Params**: `model_id` — path `modelId`
- **Returns (parsed)**: `GetFoundationModelAvailabilityResponse`
- **Returns (raw)**: `ApiResult[GetFoundationModelAvailabilityResponse, GetFoundationModelAvailabilityErrorBody]`
- **Error**: `GetFoundationModelAvailabilityErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFoundationModelAvailabilityResponse` | `amazon_bedrock/models/get_foundation_model_availability_response.py` |
| `GetFoundationModelAvailabilityErrorBody` | `amazon_bedrock/errors/get_foundation_model_availability_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_ingested_document_acl

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/get-ingested-document-acl`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_ingested_document_acl(knowledge_base_id: str, data_source_id: str, *, body: KnowledgebasesDatasourcesGetIngestedDocumentAclRequest | KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `body` — JSON body
- **Returns (parsed)**: `GetIngestedDocumentAclResponse`
- **Returns (raw)**: `ApiResult[GetIngestedDocumentAclResponse, GetIngestedDocumentAclErrorBody]`
- **Error**: `GetIngestedDocumentAclErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesDatasourcesGetIngestedDocumentAclRequest` | `amazon_bedrock/models/knowledgebases_datasources_get_ingested_document_acl_request.py` |
| `KnowledgebasesDatasourcesGetIngestedDocumentAclRequestDict` | `amazon_bedrock/models/knowledgebases_datasources_get_ingested_document_acl_request.py` |
| `GetIngestedDocumentAclResponse` | `amazon_bedrock/models/get_ingested_document_acl_response.py` |
| `GetIngestedDocumentAclErrorBody` | `amazon_bedrock/errors/get_ingested_document_acl_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.operations.get_memory

- **Route**: `GET /memories/{memoryId}/details`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_memory(memory_id: str, *, view: ViewOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `view` — query
- **Returns (parsed)**: `GetMemoryOutput`
- **Returns (raw)**: `ApiResult[GetMemoryOutput, GetMemoryErrorBody]`
- **Error**: `GetMemoryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `BedrockAgentcoreControlThrottledException` [429] · `BedrockAgentcoreControlServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewOrStr` | `amazon_bedrock/models/enums/view.py` |
| `GetMemoryOutput` | `amazon_bedrock/models/get_memory_output.py` |
| `GetMemoryErrorBody` | `amazon_bedrock/errors/get_memory_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `BedrockAgentcoreControlThrottledException` | `amazon_bedrock/models/bedrock_agentcore_control_throttled_exception.py` |
| `BedrockAgentcoreControlServiceException` | `amazon_bedrock/models/bedrock_agentcore_control_service_exception.py` |

### client.operations.get_memory_record2

- **Route**: `GET /memories/{memoryId}/memoryRecord/{memoryRecordId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_memory_record2(memory_id: str, memory_record_id: str, *, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`, `memory_record_id`
- **Params**: `memory_id` — path `memoryId` · `memory_record_id` — path `memoryRecordId` · `namespace` — query
- **Returns (parsed)**: `GetMemoryRecordOutput`
- **Returns (raw)**: `ApiResult[GetMemoryRecordOutput, GetMemoryRecord2ErrorBody]`
- **Error**: `GetMemoryRecord2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMemoryRecordOutput` | `amazon_bedrock/models/get_memory_record_output.py` |
| `GetMemoryRecord2ErrorBody` | `amazon_bedrock/errors/get_memory_record2_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.operations.get_model_invocation_job

- **Route**: `GET /model-invocation-job/{jobIdentifier}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_model_invocation_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `GetModelInvocationJobResponse`
- **Returns (raw)**: `ApiResult[GetModelInvocationJobResponse, GetModelInvocationJobErrorBody]`
- **Error**: `GetModelInvocationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetModelInvocationJobResponse` | `amazon_bedrock/models/get_model_invocation_job_response.py` |
| `GetModelInvocationJobErrorBody` | `amazon_bedrock/errors/get_model_invocation_job_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_policy_engine_summary

- **Route**: `GET /policy-engine-summaries/{policyEngineId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_policy_engine_summary(policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId`
- **Returns (parsed)**: `GetPolicyEngineSummaryResponse`
- **Returns (raw)**: `ApiResult[GetPolicyEngineSummaryResponse, GetPolicyEngineSummaryErrorBody]`
- **Error**: `GetPolicyEngineSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyEngineSummaryResponse` | `amazon_bedrock/models/get_policy_engine_summary_response.py` |
| `GetPolicyEngineSummaryErrorBody` | `amazon_bedrock/errors/get_policy_engine_summary_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_policy_generation_summary

- **Route**: `GET /policy-engines/{policyEngineId}/policy-generation-summaries/{policyGenerationId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_policy_generation_summary(policy_generation_id: str, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_generation_id`, `policy_engine_id`
- **Params**: `policy_generation_id` — path `policyGenerationId` · `policy_engine_id` — path `policyEngineId`
- **Returns (parsed)**: `GetPolicyGenerationSummaryResponse`
- **Returns (raw)**: `ApiResult[GetPolicyGenerationSummaryResponse, GetPolicyGenerationSummaryErrorBody]`
- **Error**: `GetPolicyGenerationSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyGenerationSummaryResponse` | `amazon_bedrock/models/get_policy_generation_summary_response.py` |
| `GetPolicyGenerationSummaryErrorBody` | `amazon_bedrock/errors/get_policy_generation_summary_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_policy_summary

- **Route**: `GET /policy-engines/{policyEngineId}/policy-summaries/{policyId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_policy_summary(policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`, `policy_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `policy_id` — path `policyId`
- **Returns (parsed)**: `GetPolicySummaryResponse`
- **Returns (raw)**: `ApiResult[GetPolicySummaryResponse, GetPolicySummaryErrorBody]`
- **Error**: `GetPolicySummaryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicySummaryResponse` | `amazon_bedrock/models/get_policy_summary_response.py` |
| `GetPolicySummaryErrorBody` | `amazon_bedrock/errors/get_policy_summary_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.get_use_case_for_model_access

- **Route**: `GET /use-case-for-model-access`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_use_case_for_model_access(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetUseCaseForModelAccessResponse`
- **Returns (raw)**: `ApiResult[GetUseCaseForModelAccessResponse, GetUseCaseForModelAccessErrorBody]`
- **Error**: `GetUseCaseForModelAccessErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetUseCaseForModelAccessResponse` | `amazon_bedrock/models/get_use_case_for_model_access_response.py` |
| `GetUseCaseForModelAccessErrorBody` | `amazon_bedrock/errors/get_use_case_for_model_access_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.ingest_data

- **Route**: `POST /memories/{memoryId}/ingest`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def ingest_data(memory_id: str, *, body: MemoriesIngestRequest | MemoriesIngestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `IngestDataOutput`
- **Returns (raw)**: `ApiResult[IngestDataOutput, IngestDataErrorBody]`
- **Error**: `IngestDataErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesIngestRequest` | `amazon_bedrock/models/memories_ingest_request.py` |
| `MemoriesIngestRequestDict` | `amazon_bedrock/models/memories_ingest_request.py` |
| `IngestDataOutput` | `amazon_bedrock/models/ingest_data_output.py` |
| `IngestDataErrorBody` | `amazon_bedrock/errors/ingest_data_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.operations.invoke_agent

- **Route**: `POST /agents/{agentId}/agentAliases/{agentAliasId}/sessions/{sessionId}/text`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def invoke_agent(agent_id: str, agent_alias_id: str, session_id: str, *, x_amz_source_arn: str | None = None, body: AgentsAgentAliasesSessionsSessionIdTextRequest | AgentsAgentAliasesSessionsSessionIdTextRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_id`, `agent_alias_id`, `session_id`
- **Params**: `agent_id` — path `agentId` · `agent_alias_id` — path `agentAliasId` · `session_id` — path `sessionId` · `x_amz_source_arn` — header `x-amz-source-arn` · `body` — JSON body
- **Returns (parsed)**: `InvokeAgentResponse`
- **Returns (raw)**: `ApiResult[InvokeAgentResponse, InvokeAgentErrorBody]`
- **Error**: `InvokeAgentErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AgentsAgentAliasesSessionsSessionIdTextRequest` | `amazon_bedrock/models/agents_agent_aliases_sessions_session_id_text_request.py` |
| `AgentsAgentAliasesSessionsSessionIdTextRequestDict` | `amazon_bedrock/models/agents_agent_aliases_sessions_session_id_text_request.py` |
| `InvokeAgentResponse` | `amazon_bedrock/models/invoke_agent_response.py` |
| `InvokeAgentErrorBody` | `amazon_bedrock/errors/invoke_agent_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.operations.invoke_agent_runtime_command

- **Route**: `POST /runtimes/{agentRuntimeArn}/commands`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def invoke_agent_runtime_command(agent_runtime_arn: str, *, qualifier: str | None = None, account_id: str | None = None, accept: str | None = None, x_amzn_bedrock_agent_core_runtime_session_id: str | None = None, x_amzn_trace_id: str | None = None, traceparent: str | None = None, tracestate: str | None = None, baggage: str | None = None, body: InvokeAgentRuntimeCommandRequestBody | InvokeAgentRuntimeCommandRequestBodyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_arn`
- **Params**: `agent_runtime_arn` — path `agentRuntimeArn` · `qualifier` — query · `account_id` — query `accountId` · `accept` — header `Accept` · `x_amzn_bedrock_agent_core_runtime_session_id` — header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `traceparent` — header · `tracestate` — header · `baggage` — header · `body` — JSON body
- **Returns (parsed)**: `InvokeAgentRuntimeCommandResponse`
- **Returns (raw)**: `ApiResult[InvokeAgentRuntimeCommandResponse, InvokeAgentRuntimeCommandErrorBody]`
- **Error**: `InvokeAgentRuntimeCommandErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RetryableConflictException` [409] · `RuntimeClientError` [424] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvokeAgentRuntimeCommandRequestBody` | `amazon_bedrock/models/invoke_agent_runtime_command_request_body.py` |
| `InvokeAgentRuntimeCommandRequestBodyDict` | `amazon_bedrock/models/invoke_agent_runtime_command_request_body.py` |
| `InvokeAgentRuntimeCommandResponse` | `amazon_bedrock/models/invoke_agent_runtime_command_response.py` |
| `InvokeAgentRuntimeCommandErrorBody` | `amazon_bedrock/errors/invoke_agent_runtime_command_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `RetryableConflictException` | `amazon_bedrock/models/retryable_conflict_exception.py` |
| `RuntimeClientError` | `amazon_bedrock/models/runtime_client_error.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.invoke_blueprint_optimization_async

- **Route**: `POST /invokeBlueprintOptimizationAsync`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def invoke_blueprint_optimization_async(*, body: InvokeBlueprintOptimizationAsyncRequest | InvokeBlueprintOptimizationAsyncRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `InvokeBlueprintOptimizationAsyncResponse`
- **Returns (raw)**: `ApiResult[InvokeBlueprintOptimizationAsyncResponse, InvokeBlueprintOptimizationAsyncErrorBody]`
- **Error**: `InvokeBlueprintOptimizationAsyncErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvokeBlueprintOptimizationAsyncRequest` | `amazon_bedrock/models/invoke_blueprint_optimization_async_request.py` |
| `InvokeBlueprintOptimizationAsyncRequestDict` | `amazon_bedrock/models/invoke_blueprint_optimization_async_request.py` |
| `InvokeBlueprintOptimizationAsyncResponse` | `amazon_bedrock/models/invoke_blueprint_optimization_async_response.py` |
| `InvokeBlueprintOptimizationAsyncErrorBody` | `amazon_bedrock/errors/invoke_blueprint_optimization_async_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.invoke_code_interpreter

- **Route**: `POST /code-interpreters/{codeInterpreterIdentifier}/tools/invoke`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def invoke_code_interpreter(code_interpreter_identifier: str, *, x_amzn_code_interpreter_session_id: str | None = None, x_amzn_trace_id: str | None = None, traceparent: str | None = None, body: CodeInterpretersToolsInvokeRequest | CodeInterpretersToolsInvokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `code_interpreter_identifier`
- **Params**: `code_interpreter_identifier` — path `codeInterpreterIdentifier` · `x_amzn_code_interpreter_session_id` — header `x-amzn-code-interpreter-session-id` · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `traceparent` — header · `body` — JSON body
- **Returns (parsed)**: `InvokeCodeInterpreterResponse`
- **Returns (raw)**: `ApiResult[InvokeCodeInterpreterResponse, InvokeCodeInterpreterErrorBody]`
- **Error**: `InvokeCodeInterpreterErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodeInterpretersToolsInvokeRequest` | `amazon_bedrock/models/code_interpreters_tools_invoke_request.py` |
| `CodeInterpretersToolsInvokeRequestDict` | `amazon_bedrock/models/code_interpreters_tools_invoke_request.py` |
| `InvokeCodeInterpreterResponse` | `amazon_bedrock/models/invoke_code_interpreter_response.py` |
| `InvokeCodeInterpreterErrorBody` | `amazon_bedrock/errors/invoke_code_interpreter_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.invoke_data_automation

- **Route**: `POST /#InvokeDataAutomation`
- **Auth**: `sigv4`
- **Server**: `secondary_amazon_bedrock_operations_api`
- **Signature**: `def invoke_data_automation(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, InvokeDataAutomationErrorBody]`
- **Error**: `InvokeDataAutomationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, 503, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_bedrock/models/enums/x_amz_target.py` |
| `InvokeDataAutomationErrorBody` | `amazon_bedrock/errors/invoke_data_automation_error.py` |

### client.operations.invoke_data_automation_async

- **Route**: `POST /#InvokeDataAutomationAsync`
- **Auth**: `sigv4`
- **Server**: `secondary_amazon_bedrock_operations_api`
- **Signature**: `def invoke_data_automation_async(x_amz_target: XAmzTargetInvokeDataAutomationAsyncOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, InvokeDataAutomationAsyncErrorBody]`
- **Error**: `InvokeDataAutomationAsyncErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInvokeDataAutomationAsyncOrStr` | `amazon_bedrock/models/enums/x_amz_target_invoke_data_automation_async.py` |
| `InvokeDataAutomationAsyncErrorBody` | `amazon_bedrock/errors/invoke_data_automation_async_error.py` |

### client.operations.invoke_guardrail_checks

- **Route**: `POST /guardrail-checks/invoke`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def invoke_guardrail_checks(*, body: GuardrailChecksInvokeRequest | GuardrailChecksInvokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `InvokeGuardrailChecksResponse`
- **Returns (raw)**: `ApiResult[InvokeGuardrailChecksResponse, InvokeGuardrailChecksErrorBody]`
- **Error**: `InvokeGuardrailChecksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GuardrailChecksInvokeRequest` | `amazon_bedrock/models/guardrail_checks_invoke_request.py` |
| `GuardrailChecksInvokeRequestDict` | `amazon_bedrock/models/guardrail_checks_invoke_request.py` |
| `InvokeGuardrailChecksResponse` | `amazon_bedrock/models/invoke_guardrail_checks_response.py` |
| `InvokeGuardrailChecksErrorBody` | `amazon_bedrock/errors/invoke_guardrail_checks_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

### client.operations.invoke_model_with_bidirectional_stream

- **Route**: `POST /model/{modelId}/invoke-with-bidirectional-stream`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def invoke_model_with_bidirectional_stream(model_id: str, *, body: InvokeModelWithBidirectionalStreamInput | InvokeModelWithBidirectionalStreamInputDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_id`
- **Params**: `model_id` — path `modelId` · `body` — JSON body
- **Returns (parsed)**: `InvokeModelWithBidirectionalStreamResponse`
- **Returns (raw)**: `ApiResult[InvokeModelWithBidirectionalStreamResponse, InvokeModelWithBidirectionalStreamErrorBody]`
- **Error**: `InvokeModelWithBidirectionalStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ModelTimeoutException` [408] · `ModelErrorException` [424] · `ModelNotReadyException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvokeModelWithBidirectionalStreamInput` | `amazon_bedrock/models/invoke_model_with_bidirectional_stream_input.py` |
| `InvokeModelWithBidirectionalStreamInputDict` | `amazon_bedrock/models/invoke_model_with_bidirectional_stream_input.py` |
| `InvokeModelWithBidirectionalStreamResponse` | `amazon_bedrock/models/invoke_model_with_bidirectional_stream_response.py` |
| `InvokeModelWithBidirectionalStreamErrorBody` | `amazon_bedrock/errors/invoke_model_with_bidirectional_stream_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ModelTimeoutException` | `amazon_bedrock/models/model_timeout_exception.py` |
| `ModelErrorException` | `amazon_bedrock/models/model_error_exception.py` |
| `ModelNotReadyException` | `amazon_bedrock/models/model_not_ready_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

### client.operations.invoke_web_search

- **Route**: `POST /web-search/{webSearchId}/invoke`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def invoke_web_search(web_search_id: str, *, body: WebSearchInvokeRequest | WebSearchInvokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `web_search_id`
- **Params**: `web_search_id` — path `webSearchId` · `body` — JSON body
- **Returns (parsed)**: `InvokeWebSearchOutput`
- **Returns (raw)**: `ApiResult[InvokeWebSearchOutput, InvokeWebSearchErrorBody]`
- **Error**: `InvokeWebSearchErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `BedrockAgentcoreServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebSearchInvokeRequest` | `amazon_bedrock/models/web_search_invoke_request.py` |
| `WebSearchInvokeRequestDict` | `amazon_bedrock/models/web_search_invoke_request.py` |
| `InvokeWebSearchOutput` | `amazon_bedrock/models/invoke_web_search_output.py` |
| `InvokeWebSearchErrorBody` | `amazon_bedrock/errors/invoke_web_search_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `BedrockAgentcoreServiceUnavailableException` | `amazon_bedrock/models/bedrock_agentcore_service_unavailable_exception.py` |

### client.operations.list_actors

- **Route**: `POST /memories/{memoryId}/actors`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_actors(memory_id: str, *, body: MemoriesActorsRequest | MemoriesActorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `ListActorsOutput`
- **Returns (raw)**: `ApiResult[ListActorsOutput, ListActorsErrorBody]`
- **Error**: `ListActorsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesActorsRequest` | `amazon_bedrock/models/memories_actors_request.py` |
| `MemoriesActorsRequestDict` | `amazon_bedrock/models/memories_actors_request.py` |
| `ListActorsOutput` | `amazon_bedrock/models/list_actors_output.py` |
| `ListActorsErrorBody` | `amazon_bedrock/errors/list_actors_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.operations.list_agent_runtime_versions_by_capacity_provider

- **Route**: `POST /capacity-providers/{capacityProviderId}/runtime-versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_agent_runtime_versions_by_capacity_provider(capacity_provider_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `capacity_provider_id`
- **Params**: `capacity_provider_id` — path `capacityProviderId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAgentRuntimeVersionsByCapacityProviderOutput`
- **Returns (raw)**: `ApiResult[ListAgentRuntimeVersionsByCapacityProviderOutput, ListAgentRuntimeVersionsByCapacityProviderErrorBody]`
- **Error**: `ListAgentRuntimeVersionsByCapacityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAgentRuntimeVersionsByCapacityProviderOutput` | `amazon_bedrock/models/list_agent_runtime_versions_by_capacity_provider_output.py` |
| `ListAgentRuntimeVersionsByCapacityProviderErrorBody` | `amazon_bedrock/errors/list_agent_runtime_versions_by_capacity_provider_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_automated_reasoning_policy_test_results

- **Route**: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-results`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_automated_reasoning_policy_test_results(policy_arn: str, build_workflow_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAutomatedReasoningPolicyTestResultsResponse`
- **Returns (raw)**: `ApiResult[ListAutomatedReasoningPolicyTestResultsResponse, ListAutomatedReasoningPolicyTestResultsErrorBody]`
- **Error**: `ListAutomatedReasoningPolicyTestResultsErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAutomatedReasoningPolicyTestResultsResponse` | `amazon_bedrock/models/list_automated_reasoning_policy_test_results_response.py` |
| `ListAutomatedReasoningPolicyTestResultsErrorBody` | `amazon_bedrock/errors/list_automated_reasoning_policy_test_results_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_data_automation_library_entities

- **Route**: `POST /data-automation-libraries/{libraryArn}/entityType/{entityType}/entities/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def list_data_automation_library_entities(library_arn: str, entity_type: EntityTypeOrStr, *, body: DataAutomationLibrariesEntityTypeEntitiesRequest | DataAutomationLibrariesEntityTypeEntitiesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `library_arn`, `entity_type`
- **Params**: `library_arn` — path `libraryArn` · `entity_type` — path `entityType` · `body` — JSON body
- **Returns (parsed)**: `ListDataAutomationLibraryEntitiesResponse`
- **Returns (raw)**: `ApiResult[ListDataAutomationLibraryEntitiesResponse, ListDataAutomationLibraryEntitiesErrorBody]`
- **Error**: `ListDataAutomationLibraryEntitiesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeOrStr` | `amazon_bedrock/models/enums/entity_type.py` |
| `DataAutomationLibrariesEntityTypeEntitiesRequest` | `amazon_bedrock/models/data_automation_libraries_entity_type_entities_request.py` |
| `DataAutomationLibrariesEntityTypeEntitiesRequestDict` | `amazon_bedrock/models/data_automation_libraries_entity_type_entities_request.py` |
| `ListDataAutomationLibraryEntitiesResponse` | `amazon_bedrock/models/list_data_automation_library_entities_response.py` |
| `ListDataAutomationLibraryEntitiesErrorBody` | `amazon_bedrock/errors/list_data_automation_library_entities_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_foundation_model_agreement_offers

- **Route**: `GET /list-foundation-model-agreement-offers/{modelId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_foundation_model_agreement_offers(model_id: str, *, offer_type: OfferTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_id`
- **Params**: `model_id` — path `modelId` · `offer_type` — query `offerType`
- **Returns (parsed)**: `ListFoundationModelAgreementOffersResponse`
- **Returns (raw)**: `ApiResult[ListFoundationModelAgreementOffersResponse, ListFoundationModelAgreementOffersErrorBody]`
- **Error**: `ListFoundationModelAgreementOffersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OfferTypeOrStr` | `amazon_bedrock/models/enums/offer_type.py` |
| `ListFoundationModelAgreementOffersResponse` | `amazon_bedrock/models/list_foundation_model_agreement_offers_response.py` |
| `ListFoundationModelAgreementOffersErrorBody` | `amazon_bedrock/errors/list_foundation_model_agreement_offers_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_memory_extraction_jobs

- **Route**: `POST /memories/{memoryId}/extractionJobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_memory_extraction_jobs(memory_id: str, *, body: MemoriesExtractionJobsRequest | MemoriesExtractionJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `ListMemoryExtractionJobsOutput`
- **Returns (raw)**: `ApiResult[ListMemoryExtractionJobsOutput, ListMemoryExtractionJobsErrorBody]`
- **Error**: `ListMemoryExtractionJobsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesExtractionJobsRequest` | `amazon_bedrock/models/memories_extraction_jobs_request.py` |
| `MemoriesExtractionJobsRequestDict` | `amazon_bedrock/models/memories_extraction_jobs_request.py` |
| `ListMemoryExtractionJobsOutput` | `amazon_bedrock/models/list_memory_extraction_jobs_output.py` |
| `ListMemoryExtractionJobsErrorBody` | `amazon_bedrock/errors/list_memory_extraction_jobs_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.operations.list_model_invocation_jobs

- **Route**: `GET /model-invocation-jobs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_model_invocation_jobs(*, submit_time_after: RFC3339DateTime | None = None, submit_time_before: RFC3339DateTime | None = None, status_equals: StatusEqualsAmazonBedrockOperationsApiOrStr | None = None, name_contains: str | None = None, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `submit_time_after` — query `submitTimeAfter` · `submit_time_before` — query `submitTimeBefore` · `status_equals` — query `statusEquals` · `name_contains` — query `nameContains` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `sort_by` — query `sortBy` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListModelInvocationJobsResponse`
- **Returns (raw)**: `ApiResult[ListModelInvocationJobsResponse, ListModelInvocationJobsErrorBody]`
- **Error**: `ListModelInvocationJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusEqualsAmazonBedrockOperationsApiOrStr` | `amazon_bedrock/models/enums/status_equals_amazon_bedrock_operations_api.py` |
| `SortByOrStr` | `amazon_bedrock/models/enums/sort_by.py` |
| `SortOrderOrStr` | `amazon_bedrock/models/enums/sort_order.py` |
| `ListModelInvocationJobsResponse` | `amazon_bedrock/models/list_model_invocation_jobs_response.py` |
| `ListModelInvocationJobsErrorBody` | `amazon_bedrock/errors/list_model_invocation_jobs_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_payment_connectors

- **Route**: `POST /payments/managers/{paymentManagerId}/connectors-list`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_payment_connectors(payment_manager_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`
- **Params**: `payment_manager_id` — path `paymentManagerId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPaymentConnectorsResponse`
- **Returns (raw)**: `ApiResult[ListPaymentConnectorsResponse, ListPaymentConnectorsErrorBody]`
- **Error**: `ListPaymentConnectorsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPaymentConnectorsResponse` | `amazon_bedrock/models/list_payment_connectors_response.py` |
| `ListPaymentConnectorsErrorBody` | `amazon_bedrock/errors/list_payment_connectors_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_policy_engine_summaries

- **Route**: `GET /policy-engine-summaries`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_policy_engine_summaries(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPolicyEngineSummariesResponse`
- **Returns (raw)**: `ApiResult[ListPolicyEngineSummariesResponse, ListPolicyEngineSummariesErrorBody]`
- **Error**: `ListPolicyEngineSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyEngineSummariesResponse` | `amazon_bedrock/models/list_policy_engine_summaries_response.py` |
| `ListPolicyEngineSummariesErrorBody` | `amazon_bedrock/errors/list_policy_engine_summaries_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_policy_generation_assets

- **Route**: `GET /policy-engines/{policyEngineId}/policy-generations/{policyGenerationId}/assets`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_policy_generation_assets(policy_generation_id: str, policy_engine_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_generation_id`, `policy_engine_id`
- **Params**: `policy_generation_id` — path `policyGenerationId` · `policy_engine_id` — path `policyEngineId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPolicyGenerationAssetsResponse`
- **Returns (raw)**: `ApiResult[ListPolicyGenerationAssetsResponse, ListPolicyGenerationAssetsErrorBody]`
- **Error**: `ListPolicyGenerationAssetsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyGenerationAssetsResponse` | `amazon_bedrock/models/list_policy_generation_assets_response.py` |
| `ListPolicyGenerationAssetsErrorBody` | `amazon_bedrock/errors/list_policy_generation_assets_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_policy_generation_summaries

- **Route**: `GET /policy-engines/{policyEngineId}/policy-generation-summaries`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_policy_generation_summaries(policy_engine_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPolicyGenerationSummariesResponse`
- **Returns (raw)**: `ApiResult[ListPolicyGenerationSummariesResponse, ListPolicyGenerationSummariesErrorBody]`
- **Error**: `ListPolicyGenerationSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyGenerationSummariesResponse` | `amazon_bedrock/models/list_policy_generation_summaries_response.py` |
| `ListPolicyGenerationSummariesErrorBody` | `amazon_bedrock/errors/list_policy_generation_summaries_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_policy_summaries

- **Route**: `GET /policy-engines/{policyEngineId}/policy-summaries`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_policy_summaries(policy_engine_id: str, *, next_token: str | None = None, max_results: int | None = None, target_resource_scope: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `target_resource_scope` — query `targetResourceScope`
- **Returns (parsed)**: `ListPolicySummariesResponse`
- **Returns (raw)**: `ApiResult[ListPolicySummariesResponse, ListPolicySummariesErrorBody]`
- **Error**: `ListPolicySummariesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicySummariesResponse` | `amazon_bedrock/models/list_policy_summaries_response.py` |
| `ListPolicySummariesErrorBody` | `amazon_bedrock/errors/list_policy_summaries_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /listTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_tags_for_resource(*, body: ListTagsForResourceRequestListTagsForResource | ListTagsForResourceRequestListTagsForResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceRequestListTagsForResource` | `amazon_bedrock/models/list_tags_for_resource_request_list_tags_for_resource.py` |
| `ListTagsForResourceRequestListTagsForResourceDict` | `amazon_bedrock/models/list_tags_for_resource_request_list_tags_for_resource.py` |
| `ListTagsForResourceResponse` | `amazon_bedrock/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_bedrock/errors/list_tags_for_resource_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_tags_for_resource_amazon_bedrock_operations_api

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_tags_for_resource_amazon_bedrock_operations_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `BedrockAgentListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[BedrockAgentListTagsForResourceResponse, ListTagsForResourceAmazonBedrockOperationsApiErrorBody]`
- **Error**: `ListTagsForResourceAmazonBedrockOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BedrockAgentListTagsForResourceResponse` | `amazon_bedrock/models/bedrock_agent_list_tags_for_resource_response.py` |
| `ListTagsForResourceAmazonBedrockOperationsApiErrorBody` | `amazon_bedrock/errors/list_tags_for_resource_amazon_bedrock_operations_api_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.list_tags_for_resource_amazon_bedrock_operations_api_post

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `secondary_amazon_bedrock_operations_api`
- **Signature**: `def list_tags_for_resource_amazon_bedrock_operations_api_post(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceAmazonBedrockOperationsApiPostErrorBody]`
- **Error**: `ListTagsForResourceAmazonBedrockOperationsApiPostErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_bedrock/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceAmazonBedrockOperationsApiPostErrorBody` | `amazon_bedrock/errors/list_tags_for_resource_amazon_bedrock_operations_api_post_error.py` |

### client.operations.optimize_prompt

- **Route**: `POST /optimize-prompt`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def optimize_prompt(*, body: OptimizePromptRequest | OptimizePromptRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `OptimizePromptResponse`
- **Returns (raw)**: `ApiResult[OptimizePromptResponse, OptimizePromptErrorBody]`
- **Error**: `OptimizePromptErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OptimizePromptRequest` | `amazon_bedrock/models/optimize_prompt_request.py` |
| `OptimizePromptRequestDict` | `amazon_bedrock/models/optimize_prompt_request.py` |
| `OptimizePromptResponse` | `amazon_bedrock/models/optimize_prompt_response.py` |
| `OptimizePromptErrorBody` | `amazon_bedrock/errors/optimize_prompt_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.operations.put_account_data_retention

- **Route**: `PUT /data-retention`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def put_account_data_retention(*, body: DataRetentionRequest | DataRetentionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutAccountDataRetentionResponse`
- **Returns (raw)**: `ApiResult[PutAccountDataRetentionResponse, PutAccountDataRetentionErrorBody]`
- **Error**: `PutAccountDataRetentionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataRetentionRequest` | `amazon_bedrock/models/data_retention_request.py` |
| `DataRetentionRequestDict` | `amazon_bedrock/models/data_retention_request.py` |
| `PutAccountDataRetentionResponse` | `amazon_bedrock/models/put_account_data_retention_response.py` |
| `PutAccountDataRetentionErrorBody` | `amazon_bedrock/errors/put_account_data_retention_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.put_use_case_for_model_access

- **Route**: `POST /use-case-for-model-access`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def put_use_case_for_model_access(*, body: UseCaseForModelAccessRequest | UseCaseForModelAccessRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutUseCaseForModelAccessErrorBody]`
- **Error**: `PutUseCaseForModelAccessErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UseCaseForModelAccessRequest` | `amazon_bedrock/models/use_case_for_model_access_request.py` |
| `UseCaseForModelAccessRequestDict` | `amazon_bedrock/models/use_case_for_model_access_request.py` |
| `PutUseCaseForModelAccessErrorBody` | `amazon_bedrock/errors/put_use_case_for_model_access_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.register_marketplace_model_endpoint

- **Route**: `POST /marketplace-model/endpoints/{endpointIdentifier}/registration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def register_marketplace_model_endpoint(endpoint_identifier: str, *, body: MarketplaceModelEndpointsRegistrationRequest | MarketplaceModelEndpointsRegistrationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_identifier`
- **Params**: `endpoint_identifier` — path `endpointIdentifier` · `body` — JSON body
- **Returns (parsed)**: `RegisterMarketplaceModelEndpointResponse`
- **Returns (raw)**: `ApiResult[RegisterMarketplaceModelEndpointResponse, RegisterMarketplaceModelEndpointErrorBody]`
- **Error**: `RegisterMarketplaceModelEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MarketplaceModelEndpointsRegistrationRequest` | `amazon_bedrock/models/marketplace_model_endpoints_registration_request.py` |
| `MarketplaceModelEndpointsRegistrationRequestDict` | `amazon_bedrock/models/marketplace_model_endpoints_registration_request.py` |
| `RegisterMarketplaceModelEndpointResponse` | `amazon_bedrock/models/register_marketplace_model_endpoint_response.py` |
| `RegisterMarketplaceModelEndpointErrorBody` | `amazon_bedrock/errors/register_marketplace_model_endpoint_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

### client.operations.rerank

- **Route**: `POST /rerank`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def rerank(*, body: RerankRequest | RerankRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RerankResponse`
- **Returns (raw)**: `ApiResult[RerankResponse, RerankErrorBody]`
- **Error**: `RerankErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RerankRequest` | `amazon_bedrock/models/rerank_request.py` |
| `RerankRequestDict` | `amazon_bedrock/models/rerank_request.py` |
| `RerankResponse` | `amazon_bedrock/models/rerank_response.py` |
| `RerankErrorBody` | `amazon_bedrock/errors/rerank_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.operations.retrieve

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/retrieve`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def retrieve(knowledge_base_id: str, *, body: KnowledgebasesRetrieveRequest | KnowledgebasesRetrieveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `body` — JSON body
- **Returns (parsed)**: `RetrieveResponse`
- **Returns (raw)**: `ApiResult[RetrieveResponse, RetrieveErrorBody]`
- **Error**: `RetrieveErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `KnowledgebasesRetrieveRequest` | `amazon_bedrock/models/knowledgebases_retrieve_request.py` |
| `KnowledgebasesRetrieveRequestDict` | `amazon_bedrock/models/knowledgebases_retrieve_request.py` |
| `RetrieveResponse` | `amazon_bedrock/models/retrieve_response.py` |
| `RetrieveErrorBody` | `amazon_bedrock/errors/retrieve_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.operations.retrieve_and_generate

- **Route**: `POST /retrieveAndGenerate`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def retrieve_and_generate(*, body: RetrieveAndGenerateRequest | RetrieveAndGenerateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RetrieveAndGenerateResponse`
- **Returns (raw)**: `ApiResult[RetrieveAndGenerateResponse, RetrieveAndGenerateErrorBody]`
- **Error**: `RetrieveAndGenerateErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetrieveAndGenerateRequest` | `amazon_bedrock/models/retrieve_and_generate_request.py` |
| `RetrieveAndGenerateRequestDict` | `amazon_bedrock/models/retrieve_and_generate_request.py` |
| `RetrieveAndGenerateResponse` | `amazon_bedrock/models/retrieve_and_generate_response.py` |
| `RetrieveAndGenerateErrorBody` | `amazon_bedrock/errors/retrieve_and_generate_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.operations.retrieve_and_generate_stream

- **Route**: `POST /retrieveAndGenerateStream`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def retrieve_and_generate_stream(*, body: RetrieveAndGenerateStreamRequest | RetrieveAndGenerateStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RetrieveAndGenerateStreamResponse`
- **Returns (raw)**: `ApiResult[RetrieveAndGenerateStreamResponse, RetrieveAndGenerateStreamErrorBody]`
- **Error**: `RetrieveAndGenerateStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetrieveAndGenerateStreamRequest` | `amazon_bedrock/models/retrieve_and_generate_stream_request.py` |
| `RetrieveAndGenerateStreamRequestDict` | `amazon_bedrock/models/retrieve_and_generate_stream_request.py` |
| `RetrieveAndGenerateStreamResponse` | `amazon_bedrock/models/retrieve_and_generate_stream_response.py` |
| `RetrieveAndGenerateStreamErrorBody` | `amazon_bedrock/errors/retrieve_and_generate_stream_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.operations.retrieve_memory_records

- **Route**: `POST /memories/{memoryId}/retrieve`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def retrieve_memory_records(memory_id: str, *, body: MemoriesRetrieveRequest | MemoriesRetrieveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `RetrieveMemoryRecordsOutput`
- **Returns (raw)**: `ApiResult[RetrieveMemoryRecordsOutput, RetrieveMemoryRecordsErrorBody]`
- **Error**: `RetrieveMemoryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesRetrieveRequest` | `amazon_bedrock/models/memories_retrieve_request.py` |
| `MemoriesRetrieveRequestDict` | `amazon_bedrock/models/memories_retrieve_request.py` |
| `RetrieveMemoryRecordsOutput` | `amazon_bedrock/models/retrieve_memory_records_output.py` |
| `RetrieveMemoryRecordsErrorBody` | `amazon_bedrock/errors/retrieve_memory_records_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.operations.rotate_payment_connector_credentials

- **Route**: `POST /payments/managers/{paymentManagerId}/connectors/{paymentConnectorId}/rotate-credentials`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def rotate_payment_connector_credentials(payment_manager_id: str, payment_connector_id: str, *, body: PaymentsManagersConnectorsRotateCredentialsRequest | PaymentsManagersConnectorsRotateCredentialsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `payment_manager_id`, `payment_connector_id`
- **Params**: `payment_manager_id` — path `paymentManagerId` · `payment_connector_id` — path `paymentConnectorId` · `body` — JSON body
- **Returns (parsed)**: `RotatePaymentConnectorCredentialsResponse`
- **Returns (raw)**: `ApiResult[RotatePaymentConnectorCredentialsResponse, RotatePaymentConnectorCredentialsErrorBody]`
- **Error**: `RotatePaymentConnectorCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PaymentsManagersConnectorsRotateCredentialsRequest` | `amazon_bedrock/models/payments_managers_connectors_rotate_credentials_request.py` |
| `PaymentsManagersConnectorsRotateCredentialsRequestDict` | `amazon_bedrock/models/payments_managers_connectors_rotate_credentials_request.py` |
| `RotatePaymentConnectorCredentialsResponse` | `amazon_bedrock/models/rotate_payment_connector_credentials_response.py` |
| `RotatePaymentConnectorCredentialsErrorBody` | `amazon_bedrock/errors/rotate_payment_connector_credentials_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.save_browser_session_profile

- **Route**: `PUT /browser-profiles/{profileIdentifier}/save`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def save_browser_session_profile(profile_identifier: str, *, x_amzn_trace_id: str | None = None, traceparent: str | None = None, body: BrowserProfilesSaveRequest | BrowserProfilesSaveRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_identifier`
- **Params**: `profile_identifier` — path `profileIdentifier` · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `traceparent` — header · `body` — JSON body
- **Returns (parsed)**: `SaveBrowserSessionProfileResponse`
- **Returns (raw)**: `ApiResult[SaveBrowserSessionProfileResponse, SaveBrowserSessionProfileErrorBody]`
- **Error**: `SaveBrowserSessionProfileErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowserProfilesSaveRequest` | `amazon_bedrock/models/browser_profiles_save_request.py` |
| `BrowserProfilesSaveRequestDict` | `amazon_bedrock/models/browser_profiles_save_request.py` |
| `SaveBrowserSessionProfileResponse` | `amazon_bedrock/models/save_browser_session_profile_response.py` |
| `SaveBrowserSessionProfileErrorBody` | `amazon_bedrock/errors/save_browser_session_profile_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.search_registry_records

- **Route**: `POST /registry-records/search`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_registry_records(*, body: RegistryRecordsSearchRequest | RegistryRecordsSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchRegistryRecordsResponse`
- **Returns (raw)**: `ApiResult[SearchRegistryRecordsResponse, SearchRegistryRecordsErrorBody]`
- **Error**: `SearchRegistryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RegistryRecordsSearchRequest` | `amazon_bedrock/models/registry_records_search_request.py` |
| `RegistryRecordsSearchRequestDict` | `amazon_bedrock/models/registry_records_search_request.py` |
| `SearchRegistryRecordsResponse` | `amazon_bedrock/models/search_registry_records_response.py` |
| `SearchRegistryRecordsErrorBody` | `amazon_bedrock/errors/search_registry_records_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.start_automated_reasoning_policy_build_workflow

- **Route**: `POST /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowType}/start`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def start_automated_reasoning_policy_build_workflow(policy_arn: str, build_workflow_type: BuildWorkflowTypeAmazonBedrockOperationsApiOrStr, *, x_amz_client_token: str | None = None, body: AutomatedReasoningPolicyBuildWorkflowSource | AutomatedReasoningPolicyBuildWorkflowSourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_type`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_type` — path `buildWorkflowType` · `x_amz_client_token` — header `x-amz-client-token` · `body` — JSON body
- **Returns (parsed)**: `StartAutomatedReasoningPolicyBuildWorkflowResponse`
- **Returns (raw)**: `ApiResult[StartAutomatedReasoningPolicyBuildWorkflowResponse, StartAutomatedReasoningPolicyBuildWorkflowErrorBody]`
- **Error**: `StartAutomatedReasoningPolicyBuildWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BuildWorkflowTypeAmazonBedrockOperationsApiOrStr` | `amazon_bedrock/models/enums/build_workflow_type_amazon_bedrock_operations_api.py` |
| `AutomatedReasoningPolicyBuildWorkflowSource` | `amazon_bedrock/models/automated_reasoning_policy_build_workflow_source.py` |
| `AutomatedReasoningPolicyBuildWorkflowSourceDict` | `amazon_bedrock/models/automated_reasoning_policy_build_workflow_source.py` |
| `StartAutomatedReasoningPolicyBuildWorkflowResponse` | `amazon_bedrock/models/start_automated_reasoning_policy_build_workflow_response.py` |
| `StartAutomatedReasoningPolicyBuildWorkflowErrorBody` | `amazon_bedrock/errors/start_automated_reasoning_policy_build_workflow_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.start_automated_reasoning_policy_test_workflow

- **Route**: `POST /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/test-workflows`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def start_automated_reasoning_policy_test_workflow(policy_arn: str, build_workflow_id: str, *, body: AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest | AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId` · `body` — JSON body
- **Returns (parsed)**: `StartAutomatedReasoningPolicyTestWorkflowResponse`
- **Returns (raw)**: `ApiResult[StartAutomatedReasoningPolicyTestWorkflowResponse, StartAutomatedReasoningPolicyTestWorkflowErrorBody]`
- **Error**: `StartAutomatedReasoningPolicyTestWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceInUseException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequest` | `amazon_bedrock/models/automated_reasoning_policies_build_workflows_test_workflows_request.py` |
| `AutomatedReasoningPoliciesBuildWorkflowsTestWorkflowsRequestDict` | `amazon_bedrock/models/automated_reasoning_policies_build_workflows_test_workflows_request.py` |
| `StartAutomatedReasoningPolicyTestWorkflowResponse` | `amazon_bedrock/models/start_automated_reasoning_policy_test_workflow_response.py` |
| `StartAutomatedReasoningPolicyTestWorkflowErrorBody` | `amazon_bedrock/errors/start_automated_reasoning_policy_test_workflow_error.py` |
| `ResourceInUseException` | `amazon_bedrock/models/resource_in_use_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.start_memory_extraction_job

- **Route**: `POST /memories/{memoryId}/extractionJobs/start`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_memory_extraction_job(memory_id: str, *, body: MemoriesExtractionJobsStartRequest | MemoriesExtractionJobsStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `StartMemoryExtractionJobOutput`
- **Returns (raw)**: `ApiResult[StartMemoryExtractionJobOutput, StartMemoryExtractionJobErrorBody]`
- **Error**: `StartMemoryExtractionJobErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesExtractionJobsStartRequest` | `amazon_bedrock/models/memories_extraction_jobs_start_request.py` |
| `MemoriesExtractionJobsStartRequestDict` | `amazon_bedrock/models/memories_extraction_jobs_start_request.py` |
| `StartMemoryExtractionJobOutput` | `amazon_bedrock/models/start_memory_extraction_job_output.py` |
| `StartMemoryExtractionJobErrorBody` | `amazon_bedrock/errors/start_memory_extraction_job_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.operations.stop_runtime_session

- **Route**: `POST /runtimes/{agentRuntimeArn}/stopruntimesession`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_runtime_session(agent_runtime_arn: str, x_amzn_bedrock_agent_core_runtime_session_id: str, *, qualifier: str | None = None, body: RuntimesStopruntimesessionRequest | RuntimesStopruntimesessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_arn`, `x_amzn_bedrock_agent_core_runtime_session_id`
- **Params**: `agent_runtime_arn` — path `agentRuntimeArn` · `qualifier` — query · `x_amzn_bedrock_agent_core_runtime_session_id` — header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` · `body` — JSON body
- **Returns (parsed)**: `StopRuntimeSessionResponse`
- **Returns (raw)**: `ApiResult[StopRuntimeSessionResponse, StopRuntimeSessionErrorBody]`
- **Error**: `StopRuntimeSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `RuntimeClientError` [424] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RuntimesStopruntimesessionRequest` | `amazon_bedrock/models/runtimes_stopruntimesession_request.py` |
| `RuntimesStopruntimesessionRequestDict` | `amazon_bedrock/models/runtimes_stopruntimesession_request.py` |
| `StopRuntimeSessionResponse` | `amazon_bedrock/models/stop_runtime_session_response.py` |
| `StopRuntimeSessionErrorBody` | `amazon_bedrock/errors/stop_runtime_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `RuntimeClientError` | `amazon_bedrock/models/runtime_client_error.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.submit_registry_record_for_approval

- **Route**: `POST /registries/{registryId}/records/{recordId}/submit-for-approval`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def submit_registry_record_for_approval(registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`, `record_id`
- **Params**: `registry_id` — path `registryId` · `record_id` — path `recordId`
- **Returns (parsed)**: `SubmitRegistryRecordForApprovalResponse`
- **Returns (raw)**: `ApiResult[SubmitRegistryRecordForApprovalResponse, SubmitRegistryRecordForApprovalErrorBody]`
- **Error**: `SubmitRegistryRecordForApprovalErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubmitRegistryRecordForApprovalResponse` | `amazon_bedrock/models/submit_registry_record_for_approval_response.py` |
| `SubmitRegistryRecordForApprovalErrorBody` | `amazon_bedrock/errors/submit_registry_record_for_approval_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.synchronize_gateway_targets

- **Route**: `PUT /gateways/{gatewayIdentifier}/synchronizeTargets`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def synchronize_gateway_targets(gateway_identifier: str, *, body: GatewaysSynchronizeTargetsRequest | GatewaysSynchronizeTargetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `body` — JSON body
- **Returns (parsed)**: `SynchronizeGatewayTargetsResponse`
- **Returns (raw)**: `ApiResult[SynchronizeGatewayTargetsResponse, SynchronizeGatewayTargetsErrorBody]`
- **Error**: `SynchronizeGatewayTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysSynchronizeTargetsRequest` | `amazon_bedrock/models/gateways_synchronize_targets_request.py` |
| `GatewaysSynchronizeTargetsRequestDict` | `amazon_bedrock/models/gateways_synchronize_targets_request.py` |
| `SynchronizeGatewayTargetsResponse` | `amazon_bedrock/models/synchronize_gateway_targets_response.py` |
| `SynchronizeGatewayTargetsErrorBody` | `amazon_bedrock/errors/synchronize_gateway_targets_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.tag_resource

- **Route**: `POST /tagResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def tag_resource(*, body: TagResourceRequestTagResource | TagResourceRequestTagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `TooManyTagsException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagResourceRequestTagResource` | `amazon_bedrock/models/tag_resource_request_tag_resource.py` |
| `TagResourceRequestTagResourceDict` | `amazon_bedrock/models/tag_resource_request_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_bedrock/errors/tag_resource_error.py` |
| `TooManyTagsException` | `amazon_bedrock/models/too_many_tags_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.tag_resource_amazon_bedrock_operations_api

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def tag_resource_amazon_bedrock_operations_api(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceAmazonBedrockOperationsApiErrorBody]`
- **Error**: `TagResourceAmazonBedrockOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_bedrock/models/tags_request.py` |
| `TagsRequestDict` | `amazon_bedrock/models/tags_request.py` |
| `TagResourceAmazonBedrockOperationsApiErrorBody` | `amazon_bedrock/errors/tag_resource_amazon_bedrock_operations_api_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.tag_resource_amazon_bedrock_operations_api_variant_dygmkn

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `secondary_amazon_bedrock_operations_api`
- **Signature**: `def tag_resource_amazon_bedrock_operations_api_variant_dygmkn(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody]`
- **Error**: `TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_bedrock/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceAmazonBedrockOperationsApiVariantDygmknErrorBody` | `amazon_bedrock/errors/tag_resource_amazon_bedrock_operations_api_variant_dygmkn_error.py` |

### client.operations.untag_resource

- **Route**: `POST /untagResource`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def untag_resource(*, body: UntagResourceRequestUntagResource | UntagResourceRequestUntagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceRequestUntagResource` | `amazon_bedrock/models/untag_resource_request_untag_resource.py` |
| `UntagResourceRequestUntagResourceDict` | `amazon_bedrock/models/untag_resource_request_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_bedrock/errors/untag_resource_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.untag_resource_amazon_bedrock_operations_api

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def untag_resource_amazon_bedrock_operations_api(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceAmazonBedrockOperationsApiErrorBody]`
- **Error**: `UntagResourceAmazonBedrockOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceAmazonBedrockOperationsApiErrorBody` | `amazon_bedrock/errors/untag_resource_amazon_bedrock_operations_api_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.untag_resource_amazon_bedrock_operations_api_post

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `secondary_amazon_bedrock_operations_api`
- **Signature**: `def untag_resource_amazon_bedrock_operations_api_post(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceAmazonBedrockOperationsApiPostErrorBody]`
- **Error**: `UntagResourceAmazonBedrockOperationsApiPostErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_bedrock/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceAmazonBedrockOperationsApiPostErrorBody` | `amazon_bedrock/errors/untag_resource_amazon_bedrock_operations_api_post_error.py` |

### client.operations.update_automated_reasoning_policy_annotations

- **Route**: `PATCH /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}/annotations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def update_automated_reasoning_policy_annotations(policy_arn: str, build_workflow_id: str, *, body: AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest | AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId` · `body` — JSON body
- **Returns (parsed)**: `UpdateAutomatedReasoningPolicyAnnotationsResponse`
- **Returns (raw)**: `ApiResult[UpdateAutomatedReasoningPolicyAnnotationsResponse, UpdateAutomatedReasoningPolicyAnnotationsErrorBody]`
- **Error**: `UpdateAutomatedReasoningPolicyAnnotationsErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequest` | `amazon_bedrock/models/automated_reasoning_policies_build_workflows_annotations_request.py` |
| `AutomatedReasoningPoliciesBuildWorkflowsAnnotationsRequestDict` | `amazon_bedrock/models/automated_reasoning_policies_build_workflows_annotations_request.py` |
| `UpdateAutomatedReasoningPolicyAnnotationsResponse` | `amazon_bedrock/models/update_automated_reasoning_policy_annotations_response.py` |
| `UpdateAutomatedReasoningPolicyAnnotationsErrorBody` | `amazon_bedrock/errors/update_automated_reasoning_policy_annotations_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.operations.update_memory

- **Route**: `PUT /memories/{memoryId}/update`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_memory(memory_id: str, *, body: MemoriesUpdateRequest | MemoriesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `UpdateMemoryOutput`
- **Returns (raw)**: `ApiResult[UpdateMemoryOutput, UpdateMemoryErrorBody]`
- **Error**: `UpdateMemoryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `BedrockAgentcoreControlThrottledException` [429] · `BedrockAgentcoreControlServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesUpdateRequest` | `amazon_bedrock/models/memories_update_request.py` |
| `MemoriesUpdateRequestDict` | `amazon_bedrock/models/memories_update_request.py` |
| `UpdateMemoryOutput` | `amazon_bedrock/models/update_memory_output.py` |
| `UpdateMemoryErrorBody` | `amazon_bedrock/errors/update_memory_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `BedrockAgentcoreControlThrottledException` | `amazon_bedrock/models/bedrock_agentcore_control_throttled_exception.py` |
| `BedrockAgentcoreControlServiceException` | `amazon_bedrock/models/bedrock_agentcore_control_service_exception.py` |

### client.operations.update_registry_record_status

- **Route**: `PATCH /registries/{registryId}/records/{recordId}/status`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_registry_record_status(registry_id: str, record_id: str, *, body: RegistriesRecordsStatusRequest | RegistriesRecordsStatusRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`, `record_id`
- **Params**: `registry_id` — path `registryId` · `record_id` — path `recordId` · `body` — JSON body
- **Returns (parsed)**: `UpdateRegistryRecordStatusResponse`
- **Returns (raw)**: `ApiResult[UpdateRegistryRecordStatusResponse, UpdateRegistryRecordStatusErrorBody]`
- **Error**: `UpdateRegistryRecordStatusErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RegistriesRecordsStatusRequest` | `amazon_bedrock/models/registries_records_status_request.py` |
| `RegistriesRecordsStatusRequestDict` | `amazon_bedrock/models/registries_records_status_request.py` |
| `UpdateRegistryRecordStatusResponse` | `amazon_bedrock/models/update_registry_record_status_response.py` |
| `UpdateRegistryRecordStatusErrorBody` | `amazon_bedrock/errors/update_registry_record_status_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

