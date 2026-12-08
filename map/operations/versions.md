<!-- Generated file — do not edit; regenerated with the SDK. -->

# Versions — operations

Accessor: `client.versions` · Source: `amazon_bedrock/apis/versions.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.versions.create_automated_reasoning_policy_version2

- **Route**: `POST /automated-reasoning-policies/{policyArn}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_automated_reasoning_policy_version2(policy_arn: str, *, body: AutomatedReasoningPoliciesVersionsRequest | AutomatedReasoningPoliciesVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn` · `body` — JSON body
- **Returns (parsed)**: `CreateAutomatedReasoningPolicyVersionResponse`
- **Returns (raw)**: `ApiResult[CreateAutomatedReasoningPolicyVersionResponse, CreateAutomatedReasoningPolicyVersion2ErrorBody]`
- **Error**: `CreateAutomatedReasoningPolicyVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedReasoningPoliciesVersionsRequest` | `amazon_bedrock/models/automated_reasoning_policies_versions_request.py` |
| `AutomatedReasoningPoliciesVersionsRequestDict` | `amazon_bedrock/models/automated_reasoning_policies_versions_request.py` |
| `CreateAutomatedReasoningPolicyVersionResponse` | `amazon_bedrock/models/create_automated_reasoning_policy_version_response.py` |
| `CreateAutomatedReasoningPolicyVersion2ErrorBody` | `amazon_bedrock/errors/create_automated_reasoning_policy_version2_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.create_blueprint_version

- **Route**: `POST /blueprints/{blueprintArn}/versions/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def create_blueprint_version(blueprint_arn: str, *, body: BlueprintsVersionsRequest | BlueprintsVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `blueprint_arn`
- **Params**: `blueprint_arn` — path `blueprintArn` · `body` — JSON body
- **Returns (parsed)**: `CreateBlueprintVersionResponse`
- **Returns (raw)**: `ApiResult[CreateBlueprintVersionResponse, CreateBlueprintVersionErrorBody]`
- **Error**: `CreateBlueprintVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BlueprintsVersionsRequest` | `amazon_bedrock/models/blueprints_versions_request.py` |
| `BlueprintsVersionsRequestDict` | `amazon_bedrock/models/blueprints_versions_request.py` |
| `CreateBlueprintVersionResponse` | `amazon_bedrock/models/create_blueprint_version_response.py` |
| `CreateBlueprintVersionErrorBody` | `amazon_bedrock/errors/create_blueprint_version_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.create_dataset_version

- **Route**: `POST /datasets/{datasetId}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_dataset_version(dataset_id: str, *, body: DatasetsVersionsRequest | DatasetsVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `body` — JSON body
- **Returns (parsed)**: `CreateDatasetVersionResponse`
- **Returns (raw)**: `ApiResult[CreateDatasetVersionResponse, CreateDatasetVersionErrorBody]`
- **Error**: `CreateDatasetVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasetsVersionsRequest` | `amazon_bedrock/models/datasets_versions_request.py` |
| `DatasetsVersionsRequestDict` | `amazon_bedrock/models/datasets_versions_request.py` |
| `CreateDatasetVersionResponse` | `amazon_bedrock/models/create_dataset_version_response.py` |
| `CreateDatasetVersionErrorBody` | `amazon_bedrock/errors/create_dataset_version_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.create_flow_version

- **Route**: `POST /flows/{flowIdentifier}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_flow_version(flow_identifier: str, *, body: FlowsVersionsRequest | FlowsVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateFlowVersionResponse`
- **Returns (raw)**: `ApiResult[CreateFlowVersionResponse, CreateFlowVersionErrorBody]`
- **Error**: `CreateFlowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowsVersionsRequest` | `amazon_bedrock/models/flows_versions_request.py` |
| `FlowsVersionsRequestDict` | `amazon_bedrock/models/flows_versions_request.py` |
| `CreateFlowVersionResponse` | `amazon_bedrock/models/create_flow_version_response.py` |
| `CreateFlowVersionErrorBody` | `amazon_bedrock/errors/create_flow_version_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.create_prompt_version

- **Route**: `POST /prompts/{promptIdentifier}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_prompt_version(prompt_identifier: str, *, body: PromptsVersionsRequest | PromptsVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `prompt_identifier`
- **Params**: `prompt_identifier` — path `promptIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreatePromptVersionResponse`
- **Returns (raw)**: `ApiResult[CreatePromptVersionResponse, CreatePromptVersionErrorBody]`
- **Error**: `CreatePromptVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PromptsVersionsRequest` | `amazon_bedrock/models/prompts_versions_request.py` |
| `PromptsVersionsRequestDict` | `amazon_bedrock/models/prompts_versions_request.py` |
| `CreatePromptVersionResponse` | `amazon_bedrock/models/create_prompt_version_response.py` |
| `CreatePromptVersionErrorBody` | `amazon_bedrock/errors/create_prompt_version_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.create_retrieval_instruction_version

- **Route**: `POST /retrievalinstructions/{retrievalInstructionId}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def create_retrieval_instruction_version(retrieval_instruction_id: str, *, body: RetrievalinstructionsVersionsRequest | RetrievalinstructionsVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `retrieval_instruction_id`
- **Params**: `retrieval_instruction_id` — path `retrievalInstructionId` · `body` — JSON body
- **Returns (parsed)**: `CreateRetrievalInstructionVersionResponse`
- **Returns (raw)**: `ApiResult[CreateRetrievalInstructionVersionResponse, CreateRetrievalInstructionVersionErrorBody]`
- **Error**: `CreateRetrievalInstructionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RetrievalinstructionsVersionsRequest` | `amazon_bedrock/models/retrievalinstructions_versions_request.py` |
| `RetrievalinstructionsVersionsRequestDict` | `amazon_bedrock/models/retrievalinstructions_versions_request.py` |
| `CreateRetrievalInstructionVersionResponse` | `amazon_bedrock/models/create_retrieval_instruction_version_response.py` |
| `CreateRetrievalInstructionVersionErrorBody` | `amazon_bedrock/errors/create_retrieval_instruction_version_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.delete_flow_version

- **Route**: `DELETE /flows/{flowIdentifier}/versions/{flowVersion}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def delete_flow_version(flow_identifier: str, flow_version: str, *, skip_resource_in_use_check: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `flow_version`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_version` — path `flowVersion` · `skip_resource_in_use_check` — query `skipResourceInUseCheck`
- **Returns (parsed)**: `DeleteFlowVersionResponse`
- **Returns (raw)**: `ApiResult[DeleteFlowVersionResponse, DeleteFlowVersionErrorBody]`
- **Error**: `DeleteFlowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFlowVersionResponse` | `amazon_bedrock/models/delete_flow_version_response.py` |
| `DeleteFlowVersionErrorBody` | `amazon_bedrock/errors/delete_flow_version_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.get_configuration_bundle_version

- **Route**: `GET /configuration-bundles/{bundleId}/versions/{versionId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_configuration_bundle_version(bundle_id: str, version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bundle_id`, `version_id`
- **Params**: `bundle_id` — path `bundleId` · `version_id` — path `versionId`
- **Returns (parsed)**: `GetConfigurationBundleVersionResponse`
- **Returns (raw)**: `ApiResult[GetConfigurationBundleVersionResponse, GetConfigurationBundleVersionErrorBody]`
- **Error**: `GetConfigurationBundleVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConfigurationBundleVersionResponse` | `amazon_bedrock/models/get_configuration_bundle_version_response.py` |
| `GetConfigurationBundleVersionErrorBody` | `amazon_bedrock/errors/get_configuration_bundle_version_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.get_flow_version

- **Route**: `GET /flows/{flowIdentifier}/versions/{flowVersion}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def get_flow_version(flow_identifier: str, flow_version: str, *, included_data: IncludedDataOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `flow_version`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_version` — path `flowVersion` · `included_data` — query `includedData`
- **Returns (parsed)**: `GetFlowVersionResponse`
- **Returns (raw)**: `ApiResult[GetFlowVersionResponse, GetFlowVersionErrorBody]`
- **Error**: `GetFlowVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IncludedDataOrStr` | `amazon_bedrock/models/enums/included_data.py` |
| `GetFlowVersionResponse` | `amazon_bedrock/models/get_flow_version_response.py` |
| `GetFlowVersionErrorBody` | `amazon_bedrock/errors/get_flow_version_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.list_agent_runtime_versions

- **Route**: `POST /runtimes/{agentRuntimeId}/versions/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_agent_runtime_versions(agent_runtime_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_id`
- **Params**: `agent_runtime_id` — path `agentRuntimeId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAgentRuntimeVersionsResponse`
- **Returns (raw)**: `ApiResult[ListAgentRuntimeVersionsResponse, ListAgentRuntimeVersionsErrorBody]`
- **Error**: `ListAgentRuntimeVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAgentRuntimeVersionsResponse` | `amazon_bedrock/models/list_agent_runtime_versions_response.py` |
| `ListAgentRuntimeVersionsErrorBody` | `amazon_bedrock/errors/list_agent_runtime_versions_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.list_configuration_bundle_versions

- **Route**: `POST /configuration-bundles/{bundleId}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_configuration_bundle_versions(bundle_id: str, *, next_token: str | None = None, max_results: int | None = None, body: ConfigurationBundlesVersionsRequest | ConfigurationBundlesVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bundle_id`
- **Params**: `bundle_id` — path `bundleId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListConfigurationBundleVersionsResponse`
- **Returns (raw)**: `ApiResult[ListConfigurationBundleVersionsResponse, ListConfigurationBundleVersionsErrorBody]`
- **Error**: `ListConfigurationBundleVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationBundlesVersionsRequest` | `amazon_bedrock/models/configuration_bundles_versions_request.py` |
| `ConfigurationBundlesVersionsRequestDict` | `amazon_bedrock/models/configuration_bundles_versions_request.py` |
| `ListConfigurationBundleVersionsResponse` | `amazon_bedrock/models/list_configuration_bundle_versions_response.py` |
| `ListConfigurationBundleVersionsErrorBody` | `amazon_bedrock/errors/list_configuration_bundle_versions_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.list_dataset_versions

- **Route**: `GET /datasets/{datasetId}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_dataset_versions(dataset_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDatasetVersionsResponse`
- **Returns (raw)**: `ApiResult[ListDatasetVersionsResponse, ListDatasetVersionsErrorBody]`
- **Error**: `ListDatasetVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDatasetVersionsResponse` | `amazon_bedrock/models/list_dataset_versions_response.py` |
| `ListDatasetVersionsErrorBody` | `amazon_bedrock/errors/list_dataset_versions_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.list_flow_versions

- **Route**: `GET /flows/{flowIdentifier}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_flow_versions(flow_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFlowVersionsResponse`
- **Returns (raw)**: `ApiResult[ListFlowVersionsResponse, ListFlowVersionsErrorBody]`
- **Error**: `ListFlowVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFlowVersionsResponse` | `amazon_bedrock/models/list_flow_versions_response.py` |
| `ListFlowVersionsErrorBody` | `amazon_bedrock/errors/list_flow_versions_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.list_harness_versions

- **Route**: `GET /harnesses/{harnessId}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_harness_versions(harness_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`
- **Params**: `harness_id` — path `harnessId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListHarnessVersionsResponse`
- **Returns (raw)**: `ApiResult[ListHarnessVersionsResponse, ListHarnessVersionsErrorBody]`
- **Error**: `ListHarnessVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListHarnessVersionsResponse` | `amazon_bedrock/models/list_harness_versions_response.py` |
| `ListHarnessVersionsErrorBody` | `amazon_bedrock/errors/list_harness_versions_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.versions.list_retrieval_instruction_versions

- **Route**: `GET /retrievalinstructions/{retrievalInstructionId}/versions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_actiongroups_api`
- **Signature**: `def list_retrieval_instruction_versions(retrieval_instruction_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `retrieval_instruction_id`
- **Params**: `retrieval_instruction_id` — path `retrievalInstructionId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListRetrievalInstructionVersionsResponse`
- **Returns (raw)**: `ApiResult[ListRetrievalInstructionVersionsResponse, ListRetrievalInstructionVersionsErrorBody]`
- **Error**: `ListRetrievalInstructionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRetrievalInstructionVersionsResponse` | `amazon_bedrock/models/list_retrieval_instruction_versions_response.py` |
| `ListRetrievalInstructionVersionsErrorBody` | `amazon_bedrock/errors/list_retrieval_instruction_versions_error.py` |
| `BedrockAgentValidationException` | `amazon_bedrock/models/bedrock_agent_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

