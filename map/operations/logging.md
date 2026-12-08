<!-- Generated file — do not edit; regenerated with the SDK. -->

# Logging — operations

Accessor: `client.logging` · Source: `amazon_bedrock/apis/logging.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.logging.delete_model_invocation_logging_configuration

- **Route**: `DELETE /logging/modelinvocations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def delete_model_invocation_logging_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteModelInvocationLoggingConfigurationErrorBody]`
- **Error**: `DeleteModelInvocationLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteModelInvocationLoggingConfigurationErrorBody` | `amazon_bedrock/errors/delete_model_invocation_logging_configuration_error.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.logging.get_model_invocation_logging_configuration

- **Route**: `GET /logging/modelinvocations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def get_model_invocation_logging_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetModelInvocationLoggingConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetModelInvocationLoggingConfigurationResponse, GetModelInvocationLoggingConfigurationErrorBody]`
- **Error**: `GetModelInvocationLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetModelInvocationLoggingConfigurationResponse` | `amazon_bedrock/models/get_model_invocation_logging_configuration_response.py` |
| `GetModelInvocationLoggingConfigurationErrorBody` | `amazon_bedrock/errors/get_model_invocation_logging_configuration_error.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.logging.put_model_invocation_logging_configuration

- **Route**: `PUT /logging/modelinvocations`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_advanced_prompt_optimization_jobs_api`
- **Signature**: `def put_model_invocation_logging_configuration(*, body: LoggingModelinvocationsRequest | LoggingModelinvocationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutModelInvocationLoggingConfigurationErrorBody]`
- **Error**: `PutModelInvocationLoggingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LoggingModelinvocationsRequest` | `amazon_bedrock/models/logging_modelinvocations_request.py` |
| `LoggingModelinvocationsRequestDict` | `amazon_bedrock/models/logging_modelinvocations_request.py` |
| `PutModelInvocationLoggingConfigurationErrorBody` | `amazon_bedrock/errors/put_model_invocation_logging_configuration_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

