<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataAutomationLibraries — operations

Accessor: `client.data_automation_libraries` · Source: `amazon_bedrock/apis/data_automation_libraries.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_automation_libraries.create_data_automation_library

- **Route**: `PUT /data-automation-libraries/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def create_data_automation_library(*, body: DataAutomationLibrariesRequest | DataAutomationLibrariesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDataAutomationLibraryResponse`
- **Returns (raw)**: `ApiResult[CreateDataAutomationLibraryResponse, CreateDataAutomationLibraryErrorBody]`
- **Error**: `CreateDataAutomationLibraryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationLibrariesRequest` | `amazon_bedrock/models/data_automation_libraries_request.py` |
| `DataAutomationLibrariesRequestDict` | `amazon_bedrock/models/data_automation_libraries_request.py` |
| `CreateDataAutomationLibraryResponse` | `amazon_bedrock/models/create_data_automation_library_response.py` |
| `CreateDataAutomationLibraryErrorBody` | `amazon_bedrock/errors/create_data_automation_library_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_automation_libraries.delete_data_automation_library

- **Route**: `DELETE /data-automation-libraries/{libraryArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def delete_data_automation_library(library_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `library_arn`
- **Params**: `library_arn` — path `libraryArn`
- **Returns (parsed)**: `DeleteDataAutomationLibraryResponse`
- **Returns (raw)**: `ApiResult[DeleteDataAutomationLibraryResponse, DeleteDataAutomationLibraryErrorBody]`
- **Error**: `DeleteDataAutomationLibraryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataAutomationLibraryResponse` | `amazon_bedrock/models/delete_data_automation_library_response.py` |
| `DeleteDataAutomationLibraryErrorBody` | `amazon_bedrock/errors/delete_data_automation_library_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_automation_libraries.get_data_automation_library

- **Route**: `POST /data-automation-libraries/{libraryArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def get_data_automation_library(library_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `library_arn`
- **Params**: `library_arn` — path `libraryArn`
- **Returns (parsed)**: `GetDataAutomationLibraryResponse`
- **Returns (raw)**: `ApiResult[GetDataAutomationLibraryResponse, GetDataAutomationLibraryErrorBody]`
- **Error**: `GetDataAutomationLibraryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDataAutomationLibraryResponse` | `amazon_bedrock/models/get_data_automation_library_response.py` |
| `GetDataAutomationLibraryErrorBody` | `amazon_bedrock/errors/get_data_automation_library_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_automation_libraries.list_data_automation_libraries

- **Route**: `POST /data-automation-libraries/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def list_data_automation_libraries(*, body: DataAutomationLibrariesRequestListDataAutomationLibraries | DataAutomationLibrariesRequestListDataAutomationLibrariesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListDataAutomationLibrariesResponse`
- **Returns (raw)**: `ApiResult[ListDataAutomationLibrariesResponse, ListDataAutomationLibrariesErrorBody]`
- **Error**: `ListDataAutomationLibrariesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationLibrariesRequestListDataAutomationLibraries` | `amazon_bedrock/models/data_automation_libraries_request_list_data_automation_libraries.py` |
| `DataAutomationLibrariesRequestListDataAutomationLibrariesDict` | `amazon_bedrock/models/data_automation_libraries_request_list_data_automation_libraries.py` |
| `ListDataAutomationLibrariesResponse` | `amazon_bedrock/models/list_data_automation_libraries_response.py` |
| `ListDataAutomationLibrariesErrorBody` | `amazon_bedrock/errors/list_data_automation_libraries_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_automation_libraries.update_data_automation_library

- **Route**: `PUT /data-automation-libraries/{libraryArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def update_data_automation_library(library_arn: str, *, body: DataAutomationLibrariesRequestUpdateDataAutomationLibrary | DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `library_arn`
- **Params**: `library_arn` — path `libraryArn` · `body` — JSON body
- **Returns (parsed)**: `UpdateDataAutomationLibraryResponse`
- **Returns (raw)**: `ApiResult[UpdateDataAutomationLibraryResponse, UpdateDataAutomationLibraryErrorBody]`
- **Error**: `UpdateDataAutomationLibraryErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationLibrariesRequestUpdateDataAutomationLibrary` | `amazon_bedrock/models/data_automation_libraries_request_update_data_automation_library.py` |
| `DataAutomationLibrariesRequestUpdateDataAutomationLibraryDict` | `amazon_bedrock/models/data_automation_libraries_request_update_data_automation_library.py` |
| `UpdateDataAutomationLibraryResponse` | `amazon_bedrock/models/update_data_automation_library_response.py` |
| `UpdateDataAutomationLibraryErrorBody` | `amazon_bedrock/errors/update_data_automation_library_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

