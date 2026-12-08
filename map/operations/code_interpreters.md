<!-- Generated file — do not edit; regenerated with the SDK. -->

# CodeInterpreters — operations

Accessor: `client.code_interpreters` · Source: `amazon_bedrock/apis/code_interpreters.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.code_interpreters.create_code_interpreter

- **Route**: `PUT /code-interpreters`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_code_interpreter(*, body: CodeInterpretersRequest | CodeInterpretersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateCodeInterpreterResponse`
- **Returns (raw)**: `ApiResult[CreateCodeInterpreterResponse, CreateCodeInterpreterErrorBody]`
- **Error**: `CreateCodeInterpreterErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodeInterpretersRequest` | `amazon_bedrock/models/code_interpreters_request.py` |
| `CodeInterpretersRequestDict` | `amazon_bedrock/models/code_interpreters_request.py` |
| `CreateCodeInterpreterResponse` | `amazon_bedrock/models/create_code_interpreter_response.py` |
| `CreateCodeInterpreterErrorBody` | `amazon_bedrock/errors/create_code_interpreter_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.code_interpreters.delete_code_interpreter

- **Route**: `DELETE /code-interpreters/{codeInterpreterId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_code_interpreter(code_interpreter_id: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `code_interpreter_id`
- **Params**: `code_interpreter_id` — path `codeInterpreterId` · `client_token` — query `clientToken`
- **Returns (parsed)**: `DeleteCodeInterpreterResponse`
- **Returns (raw)**: `ApiResult[DeleteCodeInterpreterResponse, DeleteCodeInterpreterErrorBody]`
- **Error**: `DeleteCodeInterpreterErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCodeInterpreterResponse` | `amazon_bedrock/models/delete_code_interpreter_response.py` |
| `DeleteCodeInterpreterErrorBody` | `amazon_bedrock/errors/delete_code_interpreter_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.code_interpreters.get_code_interpreter

- **Route**: `GET /code-interpreters/{codeInterpreterId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_code_interpreter(code_interpreter_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `code_interpreter_id`
- **Params**: `code_interpreter_id` — path `codeInterpreterId`
- **Returns (parsed)**: `GetCodeInterpreterResponse`
- **Returns (raw)**: `ApiResult[GetCodeInterpreterResponse, GetCodeInterpreterErrorBody]`
- **Error**: `GetCodeInterpreterErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCodeInterpreterResponse` | `amazon_bedrock/models/get_code_interpreter_response.py` |
| `GetCodeInterpreterErrorBody` | `amazon_bedrock/errors/get_code_interpreter_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.code_interpreters.list_code_interpreters

- **Route**: `POST /code-interpreters`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_code_interpreters(*, max_results: int | None = None, next_token: str | None = None, type_: TypeListBrowsersOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `type_` — query `type`
- **Returns (parsed)**: `ListCodeInterpretersResponse`
- **Returns (raw)**: `ApiResult[ListCodeInterpretersResponse, ListCodeInterpretersErrorBody]`
- **Error**: `ListCodeInterpretersErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListBrowsersOrStr` | `amazon_bedrock/models/enums/type_list_browsers.py` |
| `ListCodeInterpretersResponse` | `amazon_bedrock/models/list_code_interpreters_response.py` |
| `ListCodeInterpretersErrorBody` | `amazon_bedrock/errors/list_code_interpreters_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

