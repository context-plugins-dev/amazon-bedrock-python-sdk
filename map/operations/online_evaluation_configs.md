<!-- Generated file — do not edit; regenerated with the SDK. -->

# OnlineEvaluationConfigs — operations

Accessor: `client.online_evaluation_configs` · Source: `amazon_bedrock/apis/online_evaluation_configs.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.online_evaluation_configs.create_online_evaluation_config

- **Route**: `POST /online-evaluation-configs/create`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_online_evaluation_config(*, body: OnlineEvaluationConfigsCreateRequest | OnlineEvaluationConfigsCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateOnlineEvaluationConfigResponse`
- **Returns (raw)**: `ApiResult[CreateOnlineEvaluationConfigResponse, CreateOnlineEvaluationConfigErrorBody]`
- **Error**: `CreateOnlineEvaluationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OnlineEvaluationConfigsCreateRequest` | `amazon_bedrock/models/online_evaluation_configs_create_request.py` |
| `OnlineEvaluationConfigsCreateRequestDict` | `amazon_bedrock/models/online_evaluation_configs_create_request.py` |
| `CreateOnlineEvaluationConfigResponse` | `amazon_bedrock/models/create_online_evaluation_config_response.py` |
| `CreateOnlineEvaluationConfigErrorBody` | `amazon_bedrock/errors/create_online_evaluation_config_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.online_evaluation_configs.delete_online_evaluation_config

- **Route**: `DELETE /online-evaluation-configs/{onlineEvaluationConfigId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_online_evaluation_config(online_evaluation_config_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `online_evaluation_config_id`
- **Params**: `online_evaluation_config_id` — path `onlineEvaluationConfigId`
- **Returns (parsed)**: `DeleteOnlineEvaluationConfigResponse`
- **Returns (raw)**: `ApiResult[DeleteOnlineEvaluationConfigResponse, DeleteOnlineEvaluationConfigErrorBody]`
- **Error**: `DeleteOnlineEvaluationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteOnlineEvaluationConfigResponse` | `amazon_bedrock/models/delete_online_evaluation_config_response.py` |
| `DeleteOnlineEvaluationConfigErrorBody` | `amazon_bedrock/errors/delete_online_evaluation_config_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.online_evaluation_configs.get_online_evaluation_config

- **Route**: `GET /online-evaluation-configs/{onlineEvaluationConfigId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_online_evaluation_config(online_evaluation_config_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `online_evaluation_config_id`
- **Params**: `online_evaluation_config_id` — path `onlineEvaluationConfigId`
- **Returns (parsed)**: `GetOnlineEvaluationConfigResponse`
- **Returns (raw)**: `ApiResult[GetOnlineEvaluationConfigResponse, GetOnlineEvaluationConfigErrorBody]`
- **Error**: `GetOnlineEvaluationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetOnlineEvaluationConfigResponse` | `amazon_bedrock/models/get_online_evaluation_config_response.py` |
| `GetOnlineEvaluationConfigErrorBody` | `amazon_bedrock/errors/get_online_evaluation_config_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.online_evaluation_configs.list_online_evaluation_configs

- **Route**: `POST /online-evaluation-configs`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_online_evaluation_configs(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListOnlineEvaluationConfigsResponse`
- **Returns (raw)**: `ApiResult[ListOnlineEvaluationConfigsResponse, ListOnlineEvaluationConfigsErrorBody]`
- **Error**: `ListOnlineEvaluationConfigsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListOnlineEvaluationConfigsResponse` | `amazon_bedrock/models/list_online_evaluation_configs_response.py` |
| `ListOnlineEvaluationConfigsErrorBody` | `amazon_bedrock/errors/list_online_evaluation_configs_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.online_evaluation_configs.update_online_evaluation_config

- **Route**: `PUT /online-evaluation-configs/{onlineEvaluationConfigId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_online_evaluation_config(online_evaluation_config_id: str, *, body: OnlineEvaluationConfigsRequest | OnlineEvaluationConfigsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `online_evaluation_config_id`
- **Params**: `online_evaluation_config_id` — path `onlineEvaluationConfigId` · `body` — JSON body
- **Returns (parsed)**: `UpdateOnlineEvaluationConfigResponse`
- **Returns (raw)**: `ApiResult[UpdateOnlineEvaluationConfigResponse, UpdateOnlineEvaluationConfigErrorBody]`
- **Error**: `UpdateOnlineEvaluationConfigErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OnlineEvaluationConfigsRequest` | `amazon_bedrock/models/online_evaluation_configs_request.py` |
| `OnlineEvaluationConfigsRequestDict` | `amazon_bedrock/models/online_evaluation_configs_request.py` |
| `UpdateOnlineEvaluationConfigResponse` | `amazon_bedrock/models/update_online_evaluation_config_response.py` |
| `UpdateOnlineEvaluationConfigErrorBody` | `amazon_bedrock/errors/update_online_evaluation_config_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

