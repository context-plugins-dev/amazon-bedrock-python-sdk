<!-- Generated file — do not edit; regenerated with the SDK. -->

# Examples — operations

Accessor: `client.examples` · Source: `amazon_bedrock/apis/examples.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.examples.add_dataset_examples

- **Route**: `POST /datasets/{datasetId}/examples/add`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def add_dataset_examples(dataset_id: str, *, body: DatasetsExamplesAddRequest | DatasetsExamplesAddRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `body` — JSON body
- **Returns (parsed)**: `AddDatasetExamplesResponse`
- **Returns (raw)**: `ApiResult[AddDatasetExamplesResponse, AddDatasetExamplesErrorBody]`
- **Error**: `AddDatasetExamplesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasetsExamplesAddRequest` | `amazon_bedrock/models/datasets_examples_add_request.py` |
| `DatasetsExamplesAddRequestDict` | `amazon_bedrock/models/datasets_examples_add_request.py` |
| `AddDatasetExamplesResponse` | `amazon_bedrock/models/add_dataset_examples_response.py` |
| `AddDatasetExamplesErrorBody` | `amazon_bedrock/errors/add_dataset_examples_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.examples.delete_dataset_examples

- **Route**: `POST /datasets/{datasetId}/examples/delete`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_dataset_examples(dataset_id: str, *, body: DatasetsExamplesDeleteRequest | DatasetsExamplesDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `body` — JSON body
- **Returns (parsed)**: `DeleteDatasetExamplesResponse`
- **Returns (raw)**: `ApiResult[DeleteDatasetExamplesResponse, DeleteDatasetExamplesErrorBody]`
- **Error**: `DeleteDatasetExamplesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasetsExamplesDeleteRequest` | `amazon_bedrock/models/datasets_examples_delete_request.py` |
| `DatasetsExamplesDeleteRequestDict` | `amazon_bedrock/models/datasets_examples_delete_request.py` |
| `DeleteDatasetExamplesResponse` | `amazon_bedrock/models/delete_dataset_examples_response.py` |
| `DeleteDatasetExamplesErrorBody` | `amazon_bedrock/errors/delete_dataset_examples_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.examples.list_dataset_examples

- **Route**: `GET /datasets/{datasetId}/examples`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_dataset_examples(dataset_id: str, *, dataset_version: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `dataset_version` — query `datasetVersion` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDatasetExamplesResponse`
- **Returns (raw)**: `ApiResult[ListDatasetExamplesResponse, ListDatasetExamplesErrorBody]`
- **Error**: `ListDatasetExamplesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDatasetExamplesResponse` | `amazon_bedrock/models/list_dataset_examples_response.py` |
| `ListDatasetExamplesErrorBody` | `amazon_bedrock/errors/list_dataset_examples_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.examples.update_dataset_examples

- **Route**: `POST /datasets/{datasetId}/examples/update`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_dataset_examples(dataset_id: str, *, body: DatasetsExamplesUpdateRequest | DatasetsExamplesUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDatasetExamplesResponse`
- **Returns (raw)**: `ApiResult[UpdateDatasetExamplesResponse, UpdateDatasetExamplesErrorBody]`
- **Error**: `UpdateDatasetExamplesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasetsExamplesUpdateRequest` | `amazon_bedrock/models/datasets_examples_update_request.py` |
| `DatasetsExamplesUpdateRequestDict` | `amazon_bedrock/models/datasets_examples_update_request.py` |
| `UpdateDatasetExamplesResponse` | `amazon_bedrock/models/update_dataset_examples_response.py` |
| `UpdateDatasetExamplesErrorBody` | `amazon_bedrock/errors/update_dataset_examples_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

