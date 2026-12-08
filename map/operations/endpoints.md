<!-- Generated file — do not edit; regenerated with the SDK. -->

# Endpoints — operations

Accessor: `client.endpoints` · Source: `amazon_bedrock/apis/endpoints.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.endpoints.create_harness_endpoint

- **Route**: `POST /harnesses/{harnessId}/endpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_harness_endpoint(harness_id: str, *, body: HarnessesEndpointsRequest | HarnessesEndpointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`
- **Params**: `harness_id` — path `harnessId` · `body` — JSON body
- **Returns (parsed)**: `CreateHarnessEndpointResponse`
- **Returns (raw)**: `ApiResult[CreateHarnessEndpointResponse, CreateHarnessEndpointErrorBody]`
- **Error**: `CreateHarnessEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HarnessesEndpointsRequest` | `amazon_bedrock/models/harnesses_endpoints_request.py` |
| `HarnessesEndpointsRequestDict` | `amazon_bedrock/models/harnesses_endpoints_request.py` |
| `CreateHarnessEndpointResponse` | `amazon_bedrock/models/create_harness_endpoint_response.py` |
| `CreateHarnessEndpointErrorBody` | `amazon_bedrock/errors/create_harness_endpoint_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.endpoints.delete_harness_endpoint

- **Route**: `DELETE /harnesses/{harnessId}/endpoints/{endpointName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_harness_endpoint(harness_id: str, endpoint_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`, `endpoint_name`
- **Params**: `harness_id` — path `harnessId` · `endpoint_name` — path `endpointName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeleteHarnessEndpointResponse`
- **Returns (raw)**: `ApiResult[DeleteHarnessEndpointResponse, DeleteHarnessEndpointErrorBody]`
- **Error**: `DeleteHarnessEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteHarnessEndpointResponse` | `amazon_bedrock/models/delete_harness_endpoint_response.py` |
| `DeleteHarnessEndpointErrorBody` | `amazon_bedrock/errors/delete_harness_endpoint_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.endpoints.get_harness_endpoint

- **Route**: `GET /harnesses/{harnessId}/endpoints/{endpointName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_harness_endpoint(harness_id: str, endpoint_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`, `endpoint_name`
- **Params**: `harness_id` — path `harnessId` · `endpoint_name` — path `endpointName`
- **Returns (parsed)**: `GetHarnessEndpointResponse`
- **Returns (raw)**: `ApiResult[GetHarnessEndpointResponse, GetHarnessEndpointErrorBody]`
- **Error**: `GetHarnessEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetHarnessEndpointResponse` | `amazon_bedrock/models/get_harness_endpoint_response.py` |
| `GetHarnessEndpointErrorBody` | `amazon_bedrock/errors/get_harness_endpoint_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.endpoints.list_harness_endpoints

- **Route**: `GET /harnesses/{harnessId}/endpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_harness_endpoints(harness_id: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`
- **Params**: `harness_id` — path `harnessId` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListHarnessEndpointsResponse`
- **Returns (raw)**: `ApiResult[ListHarnessEndpointsResponse, ListHarnessEndpointsErrorBody]`
- **Error**: `ListHarnessEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListHarnessEndpointsResponse` | `amazon_bedrock/models/list_harness_endpoints_response.py` |
| `ListHarnessEndpointsErrorBody` | `amazon_bedrock/errors/list_harness_endpoints_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.endpoints.update_harness_endpoint

- **Route**: `PATCH /harnesses/{harnessId}/endpoints/{endpointName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_harness_endpoint(harness_id: str, endpoint_name: str, *, body: HarnessesEndpointsRequestUpdateHarnessEndpoint | HarnessesEndpointsRequestUpdateHarnessEndpointDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `harness_id`, `endpoint_name`
- **Params**: `harness_id` — path `harnessId` · `endpoint_name` — path `endpointName` · `body` — JSON body
- **Returns (parsed)**: `UpdateHarnessEndpointResponse`
- **Returns (raw)**: `ApiResult[UpdateHarnessEndpointResponse, UpdateHarnessEndpointErrorBody]`
- **Error**: `UpdateHarnessEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HarnessesEndpointsRequestUpdateHarnessEndpoint` | `amazon_bedrock/models/harnesses_endpoints_request_update_harness_endpoint.py` |
| `HarnessesEndpointsRequestUpdateHarnessEndpointDict` | `amazon_bedrock/models/harnesses_endpoints_request_update_harness_endpoint.py` |
| `UpdateHarnessEndpointResponse` | `amazon_bedrock/models/update_harness_endpoint_response.py` |
| `UpdateHarnessEndpointErrorBody` | `amazon_bedrock/errors/update_harness_endpoint_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

