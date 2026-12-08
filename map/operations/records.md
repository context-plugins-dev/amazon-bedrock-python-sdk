<!-- Generated file — do not edit; regenerated with the SDK. -->

# Records — operations

Accessor: `client.records` · Source: `amazon_bedrock/apis/records.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.records.create_registry_record

- **Route**: `POST /registries/{registryId}/records`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_registry_record(registry_id: str, *, body: RegistriesRecordsRequest | RegistriesRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`
- **Params**: `registry_id` — path `registryId` · `body` — JSON body
- **Returns (parsed)**: `CreateRegistryRecordResponse`
- **Returns (raw)**: `ApiResult[CreateRegistryRecordResponse, CreateRegistryRecordErrorBody]`
- **Error**: `CreateRegistryRecordErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RegistriesRecordsRequest` | `amazon_bedrock/models/registries_records_request.py` |
| `RegistriesRecordsRequestDict` | `amazon_bedrock/models/registries_records_request.py` |
| `CreateRegistryRecordResponse` | `amazon_bedrock/models/create_registry_record_response.py` |
| `CreateRegistryRecordErrorBody` | `amazon_bedrock/errors/create_registry_record_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.records.delete_registry_record

- **Route**: `DELETE /registries/{registryId}/records/{recordId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_registry_record(registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`, `record_id`
- **Params**: `registry_id` — path `registryId` · `record_id` — path `recordId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRegistryRecordErrorBody]`
- **Error**: `DeleteRegistryRecordErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRegistryRecordErrorBody` | `amazon_bedrock/errors/delete_registry_record_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.records.get_registry_record

- **Route**: `GET /registries/{registryId}/records/{recordId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_registry_record(registry_id: str, record_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`, `record_id`
- **Params**: `registry_id` — path `registryId` · `record_id` — path `recordId`
- **Returns (parsed)**: `GetRegistryRecordResponse`
- **Returns (raw)**: `ApiResult[GetRegistryRecordResponse, GetRegistryRecordErrorBody]`
- **Error**: `GetRegistryRecordErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRegistryRecordResponse` | `amazon_bedrock/models/get_registry_record_response.py` |
| `GetRegistryRecordErrorBody` | `amazon_bedrock/errors/get_registry_record_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.records.list_registry_records

- **Route**: `GET /registries/{registryId}/records`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_registry_records(registry_id: str, *, max_results: int | None = None, next_token: str | None = None, name: str | None = None, status: StatusListRegistryRecordsOrStr | None = None, descriptor_type: DescriptorTypeListRegistryRecordsOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`
- **Params**: `registry_id` — path `registryId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `name` — query · `status` — query · `descriptor_type` — query `descriptorType`
- **Returns (parsed)**: `ListRegistryRecordsResponse`
- **Returns (raw)**: `ApiResult[ListRegistryRecordsResponse, ListRegistryRecordsErrorBody]`
- **Error**: `ListRegistryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListRegistryRecordsOrStr` | `amazon_bedrock/models/enums/status_list_registry_records.py` |
| `DescriptorTypeListRegistryRecordsOrStr` | `amazon_bedrock/models/enums/descriptor_type_list_registry_records.py` |
| `ListRegistryRecordsResponse` | `amazon_bedrock/models/list_registry_records_response.py` |
| `ListRegistryRecordsErrorBody` | `amazon_bedrock/errors/list_registry_records_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.records.update_registry_record

- **Route**: `PATCH /registries/{registryId}/records/{recordId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_registry_record(registry_id: str, record_id: str, *, body: RegistriesRecordsRequestUpdateRegistryRecord | RegistriesRecordsRequestUpdateRegistryRecordDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `registry_id`, `record_id`
- **Params**: `registry_id` — path `registryId` · `record_id` — path `recordId` · `body` — JSON body
- **Returns (parsed)**: `UpdateRegistryRecordResponse`
- **Returns (raw)**: `ApiResult[UpdateRegistryRecordResponse, UpdateRegistryRecordErrorBody]`
- **Error**: `UpdateRegistryRecordErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RegistriesRecordsRequestUpdateRegistryRecord` | `amazon_bedrock/models/registries_records_request_update_registry_record.py` |
| `RegistriesRecordsRequestUpdateRegistryRecordDict` | `amazon_bedrock/models/registries_records_request_update_registry_record.py` |
| `UpdateRegistryRecordResponse` | `amazon_bedrock/models/update_registry_record_response.py` |
| `UpdateRegistryRecordErrorBody` | `amazon_bedrock/errors/update_registry_record_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

