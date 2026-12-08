<!-- Generated file — do not edit; regenerated with the SDK. -->

# PolicyGenerations — operations

Accessor: `client.policy_generations` · Source: `amazon_bedrock/apis/policy_generations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy_generations.get_policy_generation

- **Route**: `GET /policy-engines/{policyEngineId}/policy-generations/{policyGenerationId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_policy_generation(policy_generation_id: str, policy_engine_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_generation_id`, `policy_engine_id`
- **Params**: `policy_generation_id` — path `policyGenerationId` · `policy_engine_id` — path `policyEngineId`
- **Returns (parsed)**: `GetPolicyGenerationResponse`
- **Returns (raw)**: `ApiResult[GetPolicyGenerationResponse, GetPolicyGenerationErrorBody]`
- **Error**: `GetPolicyGenerationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyGenerationResponse` | `amazon_bedrock/models/get_policy_generation_response.py` |
| `GetPolicyGenerationErrorBody` | `amazon_bedrock/errors/get_policy_generation_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policy_generations.list_policy_generations

- **Route**: `GET /policy-engines/{policyEngineId}/policy-generations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_policy_generations(policy_engine_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListPolicyGenerationsResponse`
- **Returns (raw)**: `ApiResult[ListPolicyGenerationsResponse, ListPolicyGenerationsErrorBody]`
- **Error**: `ListPolicyGenerationsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyGenerationsResponse` | `amazon_bedrock/models/list_policy_generations_response.py` |
| `ListPolicyGenerationsErrorBody` | `amazon_bedrock/errors/list_policy_generations_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.policy_generations.start_policy_generation

- **Route**: `POST /policy-engines/{policyEngineId}/policy-generations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def start_policy_generation(policy_engine_id: str, *, body: PolicyEnginesPolicyGenerationsRequest | PolicyEnginesPolicyGenerationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_engine_id`
- **Params**: `policy_engine_id` — path `policyEngineId` · `body` — JSON body
- **Returns (parsed)**: `StartPolicyGenerationResponse`
- **Returns (raw)**: `ApiResult[StartPolicyGenerationResponse, StartPolicyGenerationErrorBody]`
- **Error**: `StartPolicyGenerationErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PolicyEnginesPolicyGenerationsRequest` | `amazon_bedrock/models/policy_engines_policy_generations_request.py` |
| `PolicyEnginesPolicyGenerationsRequestDict` | `amazon_bedrock/models/policy_engines_policy_generations_request.py` |
| `StartPolicyGenerationResponse` | `amazon_bedrock/models/start_policy_generation_response.py` |
| `StartPolicyGenerationErrorBody` | `amazon_bedrock/errors/start_policy_generation_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

