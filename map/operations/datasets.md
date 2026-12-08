<!-- Generated file — do not edit; regenerated with the SDK. -->

# Datasets — operations

Accessor: `client.datasets` · Source: `amazon_bedrock/apis/datasets.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.datasets.create_dataset

- **Route**: `POST /datasets`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_dataset(*, body: DatasetsRequest | DatasetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDatasetResponse`
- **Returns (raw)**: `ApiResult[CreateDatasetResponse, CreateDatasetErrorBody]`
- **Error**: `CreateDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasetsRequest` | `amazon_bedrock/models/datasets_request.py` |
| `DatasetsRequestDict` | `amazon_bedrock/models/datasets_request.py` |
| `CreateDatasetResponse` | `amazon_bedrock/models/create_dataset_response.py` |
| `CreateDatasetErrorBody` | `amazon_bedrock/errors/create_dataset_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.datasets.delete_dataset

- **Route**: `DELETE /datasets/{datasetId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_dataset(dataset_id: str, *, dataset_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `dataset_version` — query `datasetVersion`
- **Returns (parsed)**: `DeleteDatasetResponse`
- **Returns (raw)**: `ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]`
- **Error**: `DeleteDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDatasetResponse` | `amazon_bedrock/models/delete_dataset_response.py` |
| `DeleteDatasetErrorBody` | `amazon_bedrock/errors/delete_dataset_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.datasets.get_dataset

- **Route**: `GET /datasets/{datasetId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_dataset(dataset_id: str, *, dataset_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `dataset_version` — query `datasetVersion`
- **Returns (parsed)**: `GetDatasetResponse`
- **Returns (raw)**: `ApiResult[GetDatasetResponse, GetDatasetErrorBody]`
- **Error**: `GetDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDatasetResponse` | `amazon_bedrock/models/get_dataset_response.py` |
| `GetDatasetErrorBody` | `amazon_bedrock/errors/get_dataset_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.datasets.list_datasets

- **Route**: `GET /datasets`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_datasets(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDatasetsResponse`
- **Returns (raw)**: `ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]`
- **Error**: `ListDatasetsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDatasetsResponse` | `amazon_bedrock/models/list_datasets_response.py` |
| `ListDatasetsErrorBody` | `amazon_bedrock/errors/list_datasets_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.datasets.update_dataset

- **Route**: `PUT /datasets/{datasetId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_dataset(dataset_id: str, *, body: DatasetsRequestUpdateDataset | DatasetsRequestUpdateDatasetDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `dataset_id`
- **Params**: `dataset_id` — path `datasetId` · `body` — JSON body
- **Returns (parsed)**: `UpdateDatasetResponse`
- **Returns (raw)**: `ApiResult[UpdateDatasetResponse, UpdateDatasetErrorBody]`
- **Error**: `UpdateDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatasetsRequestUpdateDataset` | `amazon_bedrock/models/datasets_request_update_dataset.py` |
| `DatasetsRequestUpdateDatasetDict` | `amazon_bedrock/models/datasets_request_update_dataset.py` |
| `UpdateDatasetResponse` | `amazon_bedrock/models/update_dataset_response.py` |
| `UpdateDatasetErrorBody` | `amazon_bedrock/errors/update_dataset_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

