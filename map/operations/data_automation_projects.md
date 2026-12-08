<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataAutomationProjects — operations

Accessor: `client.data_automation_projects` · Source: `amazon_bedrock/apis/data_automation_projects.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_automation_projects.create_data_automation_project

- **Route**: `PUT /data-automation-projects/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def create_data_automation_project(*, body: DataAutomationProjectsRequest | DataAutomationProjectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDataAutomationProjectResponse`
- **Returns (raw)**: `ApiResult[CreateDataAutomationProjectResponse, CreateDataAutomationProjectErrorBody]`
- **Error**: `CreateDataAutomationProjectErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationProjectsRequest` | `amazon_bedrock/models/data_automation_projects_request.py` |
| `DataAutomationProjectsRequestDict` | `amazon_bedrock/models/data_automation_projects_request.py` |
| `CreateDataAutomationProjectResponse` | `amazon_bedrock/models/create_data_automation_project_response.py` |
| `CreateDataAutomationProjectErrorBody` | `amazon_bedrock/errors/create_data_automation_project_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_automation_projects.delete_data_automation_project

- **Route**: `DELETE /data-automation-projects/{projectArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def delete_data_automation_project(project_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `project_arn`
- **Params**: `project_arn` — path `projectArn`
- **Returns (parsed)**: `DeleteDataAutomationProjectResponse`
- **Returns (raw)**: `ApiResult[DeleteDataAutomationProjectResponse, DeleteDataAutomationProjectErrorBody]`
- **Error**: `DeleteDataAutomationProjectErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDataAutomationProjectResponse` | `amazon_bedrock/models/delete_data_automation_project_response.py` |
| `DeleteDataAutomationProjectErrorBody` | `amazon_bedrock/errors/delete_data_automation_project_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_automation_projects.get_data_automation_project

- **Route**: `POST /data-automation-projects/{projectArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def get_data_automation_project(project_arn: str, *, body: DataAutomationProjectsRequestGetDataAutomationProject | DataAutomationProjectsRequestGetDataAutomationProjectDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `project_arn`
- **Params**: `project_arn` — path `projectArn` · `body` — JSON body
- **Returns (parsed)**: `GetDataAutomationProjectResponse`
- **Returns (raw)**: `ApiResult[GetDataAutomationProjectResponse, GetDataAutomationProjectErrorBody]`
- **Error**: `GetDataAutomationProjectErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationProjectsRequestGetDataAutomationProject` | `amazon_bedrock/models/data_automation_projects_request_get_data_automation_project.py` |
| `DataAutomationProjectsRequestGetDataAutomationProjectDict` | `amazon_bedrock/models/data_automation_projects_request_get_data_automation_project.py` |
| `GetDataAutomationProjectResponse` | `amazon_bedrock/models/get_data_automation_project_response.py` |
| `GetDataAutomationProjectErrorBody` | `amazon_bedrock/errors/get_data_automation_project_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_automation_projects.list_data_automation_projects

- **Route**: `POST /data-automation-projects/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def list_data_automation_projects(*, body: DataAutomationProjectsRequestListDataAutomationProjects | DataAutomationProjectsRequestListDataAutomationProjectsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListDataAutomationProjectsResponse`
- **Returns (raw)**: `ApiResult[ListDataAutomationProjectsResponse, ListDataAutomationProjectsErrorBody]`
- **Error**: `ListDataAutomationProjectsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationProjectsRequestListDataAutomationProjects` | `amazon_bedrock/models/data_automation_projects_request_list_data_automation_projects.py` |
| `DataAutomationProjectsRequestListDataAutomationProjectsDict` | `amazon_bedrock/models/data_automation_projects_request_list_data_automation_projects.py` |
| `ListDataAutomationProjectsResponse` | `amazon_bedrock/models/list_data_automation_projects_response.py` |
| `ListDataAutomationProjectsErrorBody` | `amazon_bedrock/errors/list_data_automation_projects_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.data_automation_projects.update_data_automation_project

- **Route**: `PUT /data-automation-projects/{projectArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def update_data_automation_project(project_arn: str, *, body: DataAutomationProjectsRequestUpdateDataAutomationProject | DataAutomationProjectsRequestUpdateDataAutomationProjectDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `project_arn`
- **Params**: `project_arn` — path `projectArn` · `body` — JSON body
- **Returns (parsed)**: `UpdateDataAutomationProjectResponse`
- **Returns (raw)**: `ApiResult[UpdateDataAutomationProjectResponse, UpdateDataAutomationProjectErrorBody]`
- **Error**: `UpdateDataAutomationProjectErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataAutomationProjectsRequestUpdateDataAutomationProject` | `amazon_bedrock/models/data_automation_projects_request_update_data_automation_project.py` |
| `DataAutomationProjectsRequestUpdateDataAutomationProjectDict` | `amazon_bedrock/models/data_automation_projects_request_update_data_automation_project.py` |
| `UpdateDataAutomationProjectResponse` | `amazon_bedrock/models/update_data_automation_project_response.py` |
| `UpdateDataAutomationProjectErrorBody` | `amazon_bedrock/errors/update_data_automation_project_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

