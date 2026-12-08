<!-- Generated file — do not edit; regenerated with the SDK. -->

# Converse — operations

Accessor: `client.converse` · Source: `amazon_bedrock/apis/converse.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.converse.converse

- **Route**: `POST /model/{modelId}/converse`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def converse(model_id: str, *, body: ModelConverseRequest | ModelConverseRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_id`
- **Params**: `model_id` — path `modelId` · `body` — JSON body
- **Returns (parsed)**: `ConverseResponse`
- **Returns (raw)**: `ApiResult[ConverseResponse, ConverseErrorBody]`
- **Error**: `ConverseErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ModelTimeoutException` [408] · `ModelErrorException` [424] · `ModelNotReadyException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelConverseRequest` | `amazon_bedrock/models/model_converse_request.py` |
| `ModelConverseRequestDict` | `amazon_bedrock/models/model_converse_request.py` |
| `ConverseResponse` | `amazon_bedrock/models/converse_response.py` |
| `ConverseErrorBody` | `amazon_bedrock/errors/converse_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ModelTimeoutException` | `amazon_bedrock/models/model_timeout_exception.py` |
| `ModelErrorException` | `amazon_bedrock/models/model_error_exception.py` |
| `ModelNotReadyException` | `amazon_bedrock/models/model_not_ready_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

### client.converse.converse_stream

- **Route**: `POST /model/{modelId}/converse-stream`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def converse_stream(model_id: str, *, body: ModelConverseStreamRequest | ModelConverseStreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_id`
- **Params**: `model_id` — path `modelId` · `body` — JSON body
- **Returns (parsed)**: `ConverseStreamResponse`
- **Returns (raw)**: `ApiResult[ConverseStreamResponse, ConverseStreamErrorBody]`
- **Error**: `ConverseStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ModelTimeoutException` [408] · `ModelErrorException` [424] · `ModelNotReadyException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModelConverseStreamRequest` | `amazon_bedrock/models/model_converse_stream_request.py` |
| `ModelConverseStreamRequestDict` | `amazon_bedrock/models/model_converse_stream_request.py` |
| `ConverseStreamResponse` | `amazon_bedrock/models/converse_stream_response.py` |
| `ConverseStreamErrorBody` | `amazon_bedrock/errors/converse_stream_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ModelTimeoutException` | `amazon_bedrock/models/model_timeout_exception.py` |
| `ModelErrorException` | `amazon_bedrock/models/model_error_exception.py` |
| `ModelNotReadyException` | `amazon_bedrock/models/model_not_ready_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

