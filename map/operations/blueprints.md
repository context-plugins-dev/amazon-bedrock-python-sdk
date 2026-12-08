<!-- Generated file — do not edit; regenerated with the SDK. -->

# Blueprints — operations

Accessor: `client.blueprints` · Source: `amazon_bedrock/apis/blueprints.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.blueprints.create_blueprint

- **Route**: `PUT /blueprints/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def create_blueprint(*, body: BlueprintsRequest | BlueprintsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateBlueprintResponse`
- **Returns (raw)**: `ApiResult[CreateBlueprintResponse, CreateBlueprintErrorBody]`
- **Error**: `CreateBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BlueprintsRequest` | `amazon_bedrock/models/blueprints_request.py` |
| `BlueprintsRequestDict` | `amazon_bedrock/models/blueprints_request.py` |
| `CreateBlueprintResponse` | `amazon_bedrock/models/create_blueprint_response.py` |
| `CreateBlueprintErrorBody` | `amazon_bedrock/errors/create_blueprint_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.blueprints.delete_blueprint

- **Route**: `DELETE /blueprints/{blueprintArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def delete_blueprint(blueprint_arn: str, *, blueprint_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `blueprint_arn`
- **Params**: `blueprint_arn` — path `blueprintArn` · `blueprint_version` — query `blueprintVersion`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteBlueprintErrorBody]`
- **Error**: `DeleteBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteBlueprintErrorBody` | `amazon_bedrock/errors/delete_blueprint_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.blueprints.get_blueprint

- **Route**: `POST /blueprints/{blueprintArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def get_blueprint(blueprint_arn: str, *, body: BlueprintsRequestGetBlueprint | BlueprintsRequestGetBlueprintDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `blueprint_arn`
- **Params**: `blueprint_arn` — path `blueprintArn` · `body` — JSON body
- **Returns (parsed)**: `GetBlueprintResponse`
- **Returns (raw)**: `ApiResult[GetBlueprintResponse, GetBlueprintErrorBody]`
- **Error**: `GetBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BlueprintsRequestGetBlueprint` | `amazon_bedrock/models/blueprints_request_get_blueprint.py` |
| `BlueprintsRequestGetBlueprintDict` | `amazon_bedrock/models/blueprints_request_get_blueprint.py` |
| `GetBlueprintResponse` | `amazon_bedrock/models/get_blueprint_response.py` |
| `GetBlueprintErrorBody` | `amazon_bedrock/errors/get_blueprint_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.blueprints.list_blueprints

- **Route**: `POST /blueprints/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def list_blueprints(*, body: BlueprintsRequestListBlueprints | BlueprintsRequestListBlueprintsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListBlueprintsResponse`
- **Returns (raw)**: `ApiResult[ListBlueprintsResponse, ListBlueprintsErrorBody]`
- **Error**: `ListBlueprintsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BlueprintsRequestListBlueprints` | `amazon_bedrock/models/blueprints_request_list_blueprints.py` |
| `BlueprintsRequestListBlueprintsDict` | `amazon_bedrock/models/blueprints_request_list_blueprints.py` |
| `ListBlueprintsResponse` | `amazon_bedrock/models/list_blueprints_response.py` |
| `ListBlueprintsErrorBody` | `amazon_bedrock/errors/list_blueprints_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.blueprints.update_blueprint

- **Route**: `PUT /blueprints/{blueprintArn}/`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_blueprints_api`
- **Signature**: `def update_blueprint(blueprint_arn: str, *, body: BlueprintsRequestUpdateBlueprint | BlueprintsRequestUpdateBlueprintDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `blueprint_arn`
- **Params**: `blueprint_arn` — path `blueprintArn` · `body` — JSON body
- **Returns (parsed)**: `UpdateBlueprintResponse`
- **Returns (raw)**: `ApiResult[UpdateBlueprintResponse, UpdateBlueprintErrorBody]`
- **Error**: `UpdateBlueprintErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockDataAutomationValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BlueprintsRequestUpdateBlueprint` | `amazon_bedrock/models/blueprints_request_update_blueprint.py` |
| `BlueprintsRequestUpdateBlueprintDict` | `amazon_bedrock/models/blueprints_request_update_blueprint.py` |
| `UpdateBlueprintResponse` | `amazon_bedrock/models/update_blueprint_response.py` |
| `UpdateBlueprintErrorBody` | `amazon_bedrock/errors/update_blueprint_error.py` |
| `BedrockDataAutomationValidationException` | `amazon_bedrock/models/bedrock_data_automation_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

