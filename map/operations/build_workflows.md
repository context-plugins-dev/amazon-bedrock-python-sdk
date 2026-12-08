<!-- Generated file — do not edit; regenerated with the SDK. -->

# BuildWorkflows — operations

Accessor: `client.build_workflows` · Source: `amazon_bedrock/apis/build_workflows.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.build_workflows.delete_automated_reasoning_policy_build_workflow

- **Route**: `DELETE /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_automated_reasoning_policy_build_workflow(policy_arn: str, build_workflow_id: str, updated_at: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`, `updated_at`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId` · `updated_at` — query `updatedAt`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyBuildWorkflowErrorBody]`
- **Error**: `DeleteAutomatedReasoningPolicyBuildWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAutomatedReasoningPolicyBuildWorkflowErrorBody` | `amazon_bedrock/errors/delete_automated_reasoning_policy_build_workflow_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.build_workflows.get_automated_reasoning_policy_build_workflow

- **Route**: `GET /automated-reasoning-policies/{policyArn}/build-workflows/{buildWorkflowId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_automated_reasoning_policy_build_workflow(policy_arn: str, build_workflow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`, `build_workflow_id`
- **Params**: `policy_arn` — path `policyArn` · `build_workflow_id` — path `buildWorkflowId`
- **Returns (parsed)**: `GetAutomatedReasoningPolicyBuildWorkflowResponse`
- **Returns (raw)**: `ApiResult[GetAutomatedReasoningPolicyBuildWorkflowResponse, GetAutomatedReasoningPolicyBuildWorkflowErrorBody]`
- **Error**: `GetAutomatedReasoningPolicyBuildWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAutomatedReasoningPolicyBuildWorkflowResponse` | `amazon_bedrock/models/get_automated_reasoning_policy_build_workflow_response.py` |
| `GetAutomatedReasoningPolicyBuildWorkflowErrorBody` | `amazon_bedrock/errors/get_automated_reasoning_policy_build_workflow_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.build_workflows.list_automated_reasoning_policy_build_workflows

- **Route**: `GET /automated-reasoning-policies/{policyArn}/build-workflows`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_automated_reasoning_policy_build_workflows(policy_arn: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAutomatedReasoningPolicyBuildWorkflowsResponse`
- **Returns (raw)**: `ApiResult[ListAutomatedReasoningPolicyBuildWorkflowsResponse, ListAutomatedReasoningPolicyBuildWorkflowsErrorBody]`
- **Error**: `ListAutomatedReasoningPolicyBuildWorkflowsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAutomatedReasoningPolicyBuildWorkflowsResponse` | `amazon_bedrock/models/list_automated_reasoning_policy_build_workflows_response.py` |
| `ListAutomatedReasoningPolicyBuildWorkflowsErrorBody` | `amazon_bedrock/errors/list_automated_reasoning_policy_build_workflows_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

