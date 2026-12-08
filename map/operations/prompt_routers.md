<!-- Generated file — do not edit; regenerated with the SDK. -->

# PromptRouters — operations

Accessor: `client.prompt_routers` · Source: `amazon_bedrock/apis/prompt_routers.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.prompt_routers.create_prompt_router

- **Route**: `POST /prompt-routers`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def create_prompt_router(*, body: PromptRoutersRequest | PromptRoutersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreatePromptRouterResponse`
- **Returns (raw)**: `ApiResult[CreatePromptRouterResponse, CreatePromptRouterErrorBody]`
- **Error**: `CreatePromptRouterErrorBody` — **Case A (typed)**
- **Error arms**: `ConflictException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PromptRoutersRequest` | `amazon_bedrock/models/prompt_routers_request.py` |
| `PromptRoutersRequestDict` | `amazon_bedrock/models/prompt_routers_request.py` |
| `CreatePromptRouterResponse` | `amazon_bedrock/models/create_prompt_router_response.py` |
| `CreatePromptRouterErrorBody` | `amazon_bedrock/errors/create_prompt_router_error.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.prompt_routers.delete_prompt_router

- **Route**: `DELETE /prompt-routers/{promptRouterArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_prompt_router(prompt_router_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `prompt_router_arn`
- **Params**: `prompt_router_arn` — path `promptRouterArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePromptRouterErrorBody]`
- **Error**: `DeletePromptRouterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePromptRouterErrorBody` | `amazon_bedrock/errors/delete_prompt_router_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.prompt_routers.get_prompt_router

- **Route**: `GET /prompt-routers/{promptRouterArn}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_prompt_router(prompt_router_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `prompt_router_arn`
- **Params**: `prompt_router_arn` — path `promptRouterArn`
- **Returns (parsed)**: `GetPromptRouterResponse`
- **Returns (raw)**: `ApiResult[GetPromptRouterResponse, GetPromptRouterErrorBody]`
- **Error**: `GetPromptRouterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPromptRouterResponse` | `amazon_bedrock/models/get_prompt_router_response.py` |
| `GetPromptRouterErrorBody` | `amazon_bedrock/errors/get_prompt_router_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.prompt_routers.list_prompt_routers

- **Route**: `GET /prompt-routers`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def list_prompt_routers(*, max_results: int | None = None, next_token: str | None = None, type_: TypeListPromptRoutersOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `type_` — query `type`
- **Returns (parsed)**: `ListPromptRoutersResponse`
- **Returns (raw)**: `ApiResult[ListPromptRoutersResponse, ListPromptRoutersErrorBody]`
- **Error**: `ListPromptRoutersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListPromptRoutersOrStr` | `amazon_bedrock/models/enums/type_list_prompt_routers.py` |
| `ListPromptRoutersResponse` | `amazon_bedrock/models/list_prompt_routers_response.py` |
| `ListPromptRoutersErrorBody` | `amazon_bedrock/errors/list_prompt_routers_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

