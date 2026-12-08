<!-- Generated file — do not edit; regenerated with the SDK. -->

# Memoryrecords — operations

Accessor: `client.memoryrecords` · Source: `amazon_bedrock/apis/memoryrecords.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.memoryrecords.batch_create_memory_records

- **Route**: `POST /memories/{memoryId}/memoryRecords/batchCreate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_create_memory_records(memory_id: str, *, body: MemoriesMemoryRecordsBatchCreateRequest | MemoriesMemoryRecordsBatchCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `BatchCreateMemoryRecordsOutput`
- **Returns (raw)**: `ApiResult[BatchCreateMemoryRecordsOutput, BatchCreateMemoryRecordsErrorBody]`
- **Error**: `BatchCreateMemoryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesMemoryRecordsBatchCreateRequest` | `amazon_bedrock/models/memories_memory_records_batch_create_request.py` |
| `MemoriesMemoryRecordsBatchCreateRequestDict` | `amazon_bedrock/models/memories_memory_records_batch_create_request.py` |
| `BatchCreateMemoryRecordsOutput` | `amazon_bedrock/models/batch_create_memory_records_output.py` |
| `BatchCreateMemoryRecordsErrorBody` | `amazon_bedrock/errors/batch_create_memory_records_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.memoryrecords.batch_delete_memory_records

- **Route**: `POST /memories/{memoryId}/memoryRecords/batchDelete`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_delete_memory_records(memory_id: str, *, body: MemoriesMemoryRecordsBatchDeleteRequest | MemoriesMemoryRecordsBatchDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `BatchDeleteMemoryRecordsOutput`
- **Returns (raw)**: `ApiResult[BatchDeleteMemoryRecordsOutput, BatchDeleteMemoryRecordsErrorBody]`
- **Error**: `BatchDeleteMemoryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesMemoryRecordsBatchDeleteRequest` | `amazon_bedrock/models/memories_memory_records_batch_delete_request.py` |
| `MemoriesMemoryRecordsBatchDeleteRequestDict` | `amazon_bedrock/models/memories_memory_records_batch_delete_request.py` |
| `BatchDeleteMemoryRecordsOutput` | `amazon_bedrock/models/batch_delete_memory_records_output.py` |
| `BatchDeleteMemoryRecordsErrorBody` | `amazon_bedrock/errors/batch_delete_memory_records_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.memoryrecords.batch_update_memory_records

- **Route**: `POST /memories/{memoryId}/memoryRecords/batchUpdate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_update_memory_records(memory_id: str, *, body: MemoriesMemoryRecordsBatchUpdateRequest | MemoriesMemoryRecordsBatchUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `BatchUpdateMemoryRecordsOutput`
- **Returns (raw)**: `ApiResult[BatchUpdateMemoryRecordsOutput, BatchUpdateMemoryRecordsErrorBody]`
- **Error**: `BatchUpdateMemoryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesMemoryRecordsBatchUpdateRequest` | `amazon_bedrock/models/memories_memory_records_batch_update_request.py` |
| `MemoriesMemoryRecordsBatchUpdateRequestDict` | `amazon_bedrock/models/memories_memory_records_batch_update_request.py` |
| `BatchUpdateMemoryRecordsOutput` | `amazon_bedrock/models/batch_update_memory_records_output.py` |
| `BatchUpdateMemoryRecordsErrorBody` | `amazon_bedrock/errors/batch_update_memory_records_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.memoryrecords.delete_memory_record

- **Route**: `DELETE /memories/{memoryId}/memoryRecords/{memoryRecordId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_memory_record(memory_id: str, memory_record_id: str, *, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`, `memory_record_id`
- **Params**: `memory_id` — path `memoryId` · `memory_record_id` — path `memoryRecordId` · `namespace` — query
- **Returns (parsed)**: `DeleteMemoryRecordOutput`
- **Returns (raw)**: `ApiResult[DeleteMemoryRecordOutput, DeleteMemoryRecordErrorBody]`
- **Error**: `DeleteMemoryRecordErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMemoryRecordOutput` | `amazon_bedrock/models/delete_memory_record_output.py` |
| `DeleteMemoryRecordErrorBody` | `amazon_bedrock/errors/delete_memory_record_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.memoryrecords.get_memory_record

- **Route**: `GET /memories/{memoryId}/memoryRecord/{memoryRecordId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_memory_record(memory_id: str, memory_record_id: str, *, namespace: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`, `memory_record_id`
- **Params**: `memory_id` — path `memoryId` · `memory_record_id` — path `memoryRecordId` · `namespace` — query
- **Returns (parsed)**: `GetMemoryRecordOutput`
- **Returns (raw)**: `ApiResult[GetMemoryRecordOutput, GetMemoryRecordErrorBody]`
- **Error**: `GetMemoryRecordErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMemoryRecordOutput` | `amazon_bedrock/models/get_memory_record_output.py` |
| `GetMemoryRecordErrorBody` | `amazon_bedrock/errors/get_memory_record_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.memoryrecords.list_memory_records

- **Route**: `POST /memories/{memoryId}/memoryRecords`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_memory_records(memory_id: str, *, body: MemoriesMemoryRecordsRequest | MemoriesMemoryRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `ListMemoryRecordsOutput`
- **Returns (raw)**: `ApiResult[ListMemoryRecordsOutput, ListMemoryRecordsErrorBody]`
- **Error**: `ListMemoryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesMemoryRecordsRequest` | `amazon_bedrock/models/memories_memory_records_request.py` |
| `MemoriesMemoryRecordsRequestDict` | `amazon_bedrock/models/memories_memory_records_request.py` |
| `ListMemoryRecordsOutput` | `amazon_bedrock/models/list_memory_records_output.py` |
| `ListMemoryRecordsErrorBody` | `amazon_bedrock/errors/list_memory_records_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

