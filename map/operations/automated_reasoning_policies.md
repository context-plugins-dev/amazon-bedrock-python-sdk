<!-- Generated file — do not edit; regenerated with the SDK. -->

# AutomatedReasoningPolicies — operations

Accessor: `client.automated_reasoning_policies` · Source: `amazon_bedrock/apis/automated_reasoning_policies.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.automated_reasoning_policies.create_automated_reasoning_policy

- **Route**: `POST /automated-reasoning-policies`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_automated_reasoning_policy(*, body: AutomatedReasoningPoliciesRequest | AutomatedReasoningPoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAutomatedReasoningPolicyResponse`
- **Returns (raw)**: `ApiResult[CreateAutomatedReasoningPolicyResponse, CreateAutomatedReasoningPolicyErrorBody]`
- **Error**: `CreateAutomatedReasoningPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedReasoningPoliciesRequest` | `amazon_bedrock/models/automated_reasoning_policies_request.py` |
| `AutomatedReasoningPoliciesRequestDict` | `amazon_bedrock/models/automated_reasoning_policies_request.py` |
| `CreateAutomatedReasoningPolicyResponse` | `amazon_bedrock/models/create_automated_reasoning_policy_response.py` |
| `CreateAutomatedReasoningPolicyErrorBody` | `amazon_bedrock/errors/create_automated_reasoning_policy_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.automated_reasoning_policies.delete_automated_reasoning_policy

- **Route**: `DELETE /automated-reasoning-policies/{policyArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_automated_reasoning_policy(policy_arn: str, *, force: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn` · `force` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAutomatedReasoningPolicyErrorBody]`
- **Error**: `DeleteAutomatedReasoningPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAutomatedReasoningPolicyErrorBody` | `amazon_bedrock/errors/delete_automated_reasoning_policy_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.automated_reasoning_policies.get_automated_reasoning_policy

- **Route**: `GET /automated-reasoning-policies/{policyArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_automated_reasoning_policy(policy_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn`
- **Returns (parsed)**: `GetAutomatedReasoningPolicyResponse`
- **Returns (raw)**: `ApiResult[GetAutomatedReasoningPolicyResponse, GetAutomatedReasoningPolicyErrorBody]`
- **Error**: `GetAutomatedReasoningPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAutomatedReasoningPolicyResponse` | `amazon_bedrock/models/get_automated_reasoning_policy_response.py` |
| `GetAutomatedReasoningPolicyErrorBody` | `amazon_bedrock/errors/get_automated_reasoning_policy_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.automated_reasoning_policies.list_automated_reasoning_policies

- **Route**: `GET /automated-reasoning-policies`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_automated_reasoning_policies(*, policy_arn: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `policy_arn` — query `policyArn` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAutomatedReasoningPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListAutomatedReasoningPoliciesResponse, ListAutomatedReasoningPoliciesErrorBody]`
- **Error**: `ListAutomatedReasoningPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAutomatedReasoningPoliciesResponse` | `amazon_bedrock/models/list_automated_reasoning_policies_response.py` |
| `ListAutomatedReasoningPoliciesErrorBody` | `amazon_bedrock/errors/list_automated_reasoning_policies_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.automated_reasoning_policies.update_automated_reasoning_policy

- **Route**: `PATCH /automated-reasoning-policies/{policyArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def update_automated_reasoning_policy(policy_arn: str, *, body: AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy | AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_arn`
- **Params**: `policy_arn` — path `policyArn` · `body` — JSON body
- **Returns (parsed)**: `UpdateAutomatedReasoningPolicyResponse`
- **Returns (raw)**: `ApiResult[UpdateAutomatedReasoningPolicyResponse, UpdateAutomatedReasoningPolicyErrorBody]`
- **Error**: `UpdateAutomatedReasoningPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy` | `amazon_bedrock/models/automated_reasoning_policies_request_update_automated_reasoning_policy.py` |
| `AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict` | `amazon_bedrock/models/automated_reasoning_policies_request_update_automated_reasoning_policy.py` |
| `UpdateAutomatedReasoningPolicyResponse` | `amazon_bedrock/models/update_automated_reasoning_policy_response.py` |
| `UpdateAutomatedReasoningPolicyErrorBody` | `amazon_bedrock/errors/update_automated_reasoning_policy_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

