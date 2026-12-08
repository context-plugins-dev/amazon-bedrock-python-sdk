<!-- Generated file — do not edit; regenerated with the SDK. -->

# Stop — operations

Accessor: `client.stop` · Source: `amazon_bedrock/apis/stop.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stop.stop_advanced_prompt_optimization_job

- **Route**: `POST /advanced-prompt-optimization-jobs/{jobIdentifier}/stop`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def stop_advanced_prompt_optimization_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopAdvancedPromptOptimizationJobErrorBody]`
- **Error**: `StopAdvancedPromptOptimizationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopAdvancedPromptOptimizationJobErrorBody` | `amazon_bedrock/errors/stop_advanced_prompt_optimization_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.stop.stop_batch_evaluation

- **Route**: `POST /evaluations/batch-evaluate/{batchEvaluationId}/stop`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_batch_evaluation(batch_evaluation_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `batch_evaluation_id`
- **Params**: `batch_evaluation_id` — path `batchEvaluationId`
- **Returns (parsed)**: `StopBatchEvaluationResponse`
- **Returns (raw)**: `ApiResult[StopBatchEvaluationResponse, StopBatchEvaluationErrorBody]`
- **Error**: `StopBatchEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `UnauthorizedException` [401] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopBatchEvaluationResponse` | `amazon_bedrock/models/stop_batch_evaluation_response.py` |
| `StopBatchEvaluationErrorBody` | `amazon_bedrock/errors/stop_batch_evaluation_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `UnauthorizedException` | `amazon_bedrock/models/unauthorized_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.stop.stop_evaluation_job

- **Route**: `POST /evaluation-job/{jobIdentifier}/stop`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def stop_evaluation_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopEvaluationJobErrorBody]`
- **Error**: `StopEvaluationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopEvaluationJobErrorBody` | `amazon_bedrock/errors/stop_evaluation_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.stop.stop_flow_execution

- **Route**: `POST /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/stop`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def stop_flow_execution(flow_identifier: str, flow_alias_identifier: str, execution_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `flow_alias_identifier`, `execution_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_alias_identifier` — path `flowAliasIdentifier` · `execution_identifier` — path `executionIdentifier`
- **Returns (parsed)**: `StopFlowExecutionResponse`
- **Returns (raw)**: `ApiResult[StopFlowExecutionResponse, StopFlowExecutionErrorBody]`
- **Error**: `StopFlowExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopFlowExecutionResponse` | `amazon_bedrock/models/stop_flow_execution_response.py` |
| `StopFlowExecutionErrorBody` | `amazon_bedrock/errors/stop_flow_execution_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

### client.stop.stop_ingestion_job

- **Route**: `POST /knowledgebases/{knowledgeBaseId}/datasources/{dataSourceId}/ingestionjobs/{ingestionJobId}/stop`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def stop_ingestion_job(knowledge_base_id: str, data_source_id: str, ingestion_job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `knowledge_base_id`, `data_source_id`, `ingestion_job_id`
- **Params**: `knowledge_base_id` — path `knowledgeBaseId` · `data_source_id` — path `dataSourceId` · `ingestion_job_id` — path `ingestionJobId`
- **Returns (parsed)**: `StopIngestionJobResponse`
- **Returns (raw)**: `ApiResult[StopIngestionJobResponse, StopIngestionJobErrorBody]`
- **Error**: `StopIngestionJobErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopIngestionJobResponse` | `amazon_bedrock/models/stop_ingestion_job_response.py` |
| `StopIngestionJobErrorBody` | `amazon_bedrock/errors/stop_ingestion_job_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.stop.stop_model_customization_job

- **Route**: `POST /model-customization-jobs/{jobIdentifier}/stop`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def stop_model_customization_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopModelCustomizationJobErrorBody]`
- **Error**: `StopModelCustomizationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopModelCustomizationJobErrorBody` | `amazon_bedrock/errors/stop_model_customization_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.stop.stop_model_invocation_job

- **Route**: `POST /model-invocation-job/{jobIdentifier}/stop`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def stop_model_invocation_job(job_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_identifier`
- **Params**: `job_identifier` — path `jobIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopModelInvocationJobErrorBody]`
- **Error**: `StopModelInvocationJobErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopModelInvocationJobErrorBody` | `amazon_bedrock/errors/stop_model_invocation_job_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

