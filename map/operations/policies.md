<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policies — operations

Accessor: `client.policies` · Source: `amazon_bedrock/apis/policies.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policies.create_policy

- **Route**: `POST /policy-engines/{policyEngineId}/policies`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_policy(policy_engine_id: str, *, body: PolicyEnginesPoliciesRequest | PolicyEnginesPoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `body` — JSON body
- **Returns (parsed)**: `CreatePolicyResponse`
- **Returns (raw)**: `ApiResult[CreatePolicyResponse, CreatePolicyErrorBody]`
- **Error**: `CreatePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyEnginesPoliciesRequest` | `amazon_bedrock/models/policy_engines_policies_request.py` |
| `PolicyEnginesPoliciesRequestDict` | `amazon_bedrock/models/policy_engines_policies_request.py` |
| `CreatePolicyResponse` | `amazon_bedrock/models/create_policy_response.py` |
| `CreatePolicyErrorBody` | `amazon_bedrock/errors/create_policy_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policies.delete_policy

- **Route**: `DELETE /policy-engines/{policyEngineId}/policies/{policyId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_policy(policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`, `policy_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `policy_id` — path `policyId`
- **Returns (parsed)**: `DeletePolicyResponse`
- **Returns (raw)**: `ApiResult[DeletePolicyResponse, DeletePolicyErrorBody]`
- **Error**: `DeletePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePolicyResponse` | `amazon_bedrock/models/delete_policy_response.py` |
| `DeletePolicyErrorBody` | `amazon_bedrock/errors/delete_policy_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policies.get_policy

- **Route**: `GET /policy-engines/{policyEngineId}/policies/{policyId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_policy(policy_engine_id: str, policy_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`, `policy_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `policy_id` — path `policyId`
- **Returns (parsed)**: `GetPolicyResponse`
- **Returns (raw)**: `ApiResult[GetPolicyResponse, GetPolicyErrorBody]`
- **Error**: `GetPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyResponse` | `amazon_bedrock/models/get_policy_response.py` |
| `GetPolicyErrorBody` | `amazon_bedrock/errors/get_policy_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policies.list_policies

- **Route**: `GET /policy-engines/{policyEngineId}/policies`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_policies(policy_engine_id: str, *, next_token: str | None = None, max_results: int | None = None, target_resource_scope: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `target_resource_scope` — query `targetResourceScope`
- **Returns (parsed)**: `ListPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListPoliciesResponse, ListPoliciesErrorBody]`
- **Error**: `ListPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPoliciesResponse` | `amazon_bedrock/models/list_policies_response.py` |
| `ListPoliciesErrorBody` | `amazon_bedrock/errors/list_policies_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policies.update_policy

- **Route**: `PATCH /policy-engines/{policyEngineId}/policies/{policyId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_policy(policy_engine_id: str, policy_id: str, *, body: PolicyEnginesPoliciesRequestUpdatePolicy | PolicyEnginesPoliciesRequestUpdatePolicyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`, `policy_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `policy_id` — path `policyId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePolicyResponse`
- **Returns (raw)**: `ApiResult[UpdatePolicyResponse, UpdatePolicyErrorBody]`
- **Error**: `UpdatePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyEnginesPoliciesRequestUpdatePolicy` | `amazon_bedrock/models/policy_engines_policies_request_update_policy.py` |
| `PolicyEnginesPoliciesRequestUpdatePolicyDict` | `amazon_bedrock/models/policy_engines_policies_request_update_policy.py` |
| `UpdatePolicyResponse` | `amazon_bedrock/models/update_policy_response.py` |
| `UpdatePolicyErrorBody` | `amazon_bedrock/errors/update_policy_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

