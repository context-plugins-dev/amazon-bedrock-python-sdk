<!-- Generated file — do not edit; regenerated with the SDK. -->

# PolicyEngines — operations

Accessor: `client.policy_engines` · Source: `amazon_bedrock/apis/policy_engines.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy_engines.create_policy_engine

- **Route**: `POST /policy-engines`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_policy_engine(*, body: PolicyEnginesRequest | PolicyEnginesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePolicyEngineResponse`
- **Returns (raw)**: `ApiResult[CreatePolicyEngineResponse, CreatePolicyEngineErrorBody]`
- **Error**: `CreatePolicyEngineErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyEnginesRequest` | `amazon_bedrock/models/policy_engines_request.py` |
| `PolicyEnginesRequestDict` | `amazon_bedrock/models/policy_engines_request.py` |
| `CreatePolicyEngineResponse` | `amazon_bedrock/models/create_policy_engine_response.py` |
| `CreatePolicyEngineErrorBody` | `amazon_bedrock/errors/create_policy_engine_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policy_engines.delete_policy_engine

- **Route**: `DELETE /policy-engines/{policyEngineId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_policy_engine(policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId`
- **Returns (parsed)**: `DeletePolicyEngineResponse`
- **Returns (raw)**: `ApiResult[DeletePolicyEngineResponse, DeletePolicyEngineErrorBody]`
- **Error**: `DeletePolicyEngineErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePolicyEngineResponse` | `amazon_bedrock/models/delete_policy_engine_response.py` |
| `DeletePolicyEngineErrorBody` | `amazon_bedrock/errors/delete_policy_engine_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policy_engines.get_policy_engine

- **Route**: `GET /policy-engines/{policyEngineId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_policy_engine(policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId`
- **Returns (parsed)**: `GetPolicyEngineResponse`
- **Returns (raw)**: `ApiResult[GetPolicyEngineResponse, GetPolicyEngineErrorBody]`
- **Error**: `GetPolicyEngineErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyEngineResponse` | `amazon_bedrock/models/get_policy_engine_response.py` |
| `GetPolicyEngineErrorBody` | `amazon_bedrock/errors/get_policy_engine_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policy_engines.list_policy_engines

- **Route**: `GET /policy-engines`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_policy_engines(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPolicyEnginesResponse`
- **Returns (raw)**: `ApiResult[ListPolicyEnginesResponse, ListPolicyEnginesErrorBody]`
- **Error**: `ListPolicyEnginesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyEnginesResponse` | `amazon_bedrock/models/list_policy_engines_response.py` |
| `ListPolicyEnginesErrorBody` | `amazon_bedrock/errors/list_policy_engines_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policy_engines.update_policy_engine

- **Route**: `PATCH /policy-engines/{policyEngineId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_policy_engine(policy_engine_id: str, *, body: PolicyEnginesRequestUpdatePolicyEngine | PolicyEnginesRequestUpdatePolicyEngineDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `body` — JSON body
- **Returns (parsed)**: `UpdatePolicyEngineResponse`
- **Returns (raw)**: `ApiResult[UpdatePolicyEngineResponse, UpdatePolicyEngineErrorBody]`
- **Error**: `UpdatePolicyEngineErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyEnginesRequestUpdatePolicyEngine` | `amazon_bedrock/models/policy_engines_request_update_policy_engine.py` |
| `PolicyEnginesRequestUpdatePolicyEngineDict` | `amazon_bedrock/models/policy_engines_request_update_policy_engine.py` |
| `UpdatePolicyEngineResponse` | `amazon_bedrock/models/update_policy_engine_response.py` |
| `UpdatePolicyEngineErrorBody` | `amazon_bedrock/errors/update_policy_engine_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

