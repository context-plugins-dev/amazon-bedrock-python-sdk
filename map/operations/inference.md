<!-- Generated file — do not edit; regenerated with the SDK. -->

# Inference — operations

Accessor: `client.inference` · Source: `amazon_bedrock/apis/inference.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.inference.invoke_model

- **Route**: `POST /model/{modelId}/invoke`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def invoke_model(model_id: str, *, accept: str | None = None, x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None, x_amzn_bedrock_guardrail_identifier: str | None = None, x_amzn_bedrock_guardrail_version: str | None = None, x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None, x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None, x_amzn_bedrock_request_metadata: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_id`
- **Params**: `model_id` — path `modelId` · `accept` — header `Accept` · `x_amzn_bedrock_trace` — header `X-Amzn-Bedrock-Trace` · `x_amzn_bedrock_guardrail_identifier` — header `X-Amzn-Bedrock-GuardrailIdentifier` · `x_amzn_bedrock_guardrail_version` — header `X-Amzn-Bedrock-GuardrailVersion` · `x_amzn_bedrock_performance_config_latency` — header `X-Amzn-Bedrock-PerformanceConfig-Latency` · `x_amzn_bedrock_service_tier` — header `X-Amzn-Bedrock-Service-Tier` · `x_amzn_bedrock_request_metadata` — header `X-Amzn-Bedrock-Request-Metadata` · `body` — JSON body
- **Returns (parsed)**: `InvokeModelResponse`
- **Returns (raw)**: `ApiResult[InvokeModelResponse, InvokeModelErrorBody]`
- **Error**: `InvokeModelErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ModelTimeoutException` [408] · `ModelErrorException` [424] · `ModelNotReadyException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XAmznBedrockTraceOrStr` | `amazon_bedrock/models/enums/x_amzn_bedrock_trace.py` |
| `XAmznBedrockPerformanceConfigLatencyOrStr` | `amazon_bedrock/models/enums/x_amzn_bedrock_performance_config_latency.py` |
| `XAmznBedrockServiceTierOrStr` | `amazon_bedrock/models/enums/x_amzn_bedrock_service_tier.py` |
| `InvokeModelResponse` | `amazon_bedrock/models/invoke_model_response.py` |
| `InvokeModelErrorBody` | `amazon_bedrock/errors/invoke_model_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ModelTimeoutException` | `amazon_bedrock/models/model_timeout_exception.py` |
| `ModelErrorException` | `amazon_bedrock/models/model_error_exception.py` |
| `ModelNotReadyException` | `amazon_bedrock/models/model_not_ready_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

### client.inference.invoke_model_with_response_stream

- **Route**: `POST /model/{modelId}/invoke-with-response-stream`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_async_invoke_api`
- **Signature**: `def invoke_model_with_response_stream(model_id: str, *, x_amzn_bedrock_accept: str | None = None, x_amzn_bedrock_trace: XAmznBedrockTraceOrStr | None = None, x_amzn_bedrock_guardrail_identifier: str | None = None, x_amzn_bedrock_guardrail_version: str | None = None, x_amzn_bedrock_performance_config_latency: XAmznBedrockPerformanceConfigLatencyOrStr | None = None, x_amzn_bedrock_service_tier: XAmznBedrockServiceTierOrStr | None = None, x_amzn_bedrock_request_metadata: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `model_id`
- **Params**: `model_id` — path `modelId` · `x_amzn_bedrock_accept` — header `X-Amzn-Bedrock-Accept` · `x_amzn_bedrock_trace` — header `X-Amzn-Bedrock-Trace` · `x_amzn_bedrock_guardrail_identifier` — header `X-Amzn-Bedrock-GuardrailIdentifier` · `x_amzn_bedrock_guardrail_version` — header `X-Amzn-Bedrock-GuardrailVersion` · `x_amzn_bedrock_performance_config_latency` — header `X-Amzn-Bedrock-PerformanceConfig-Latency` · `x_amzn_bedrock_service_tier` — header `X-Amzn-Bedrock-Service-Tier` · `x_amzn_bedrock_request_metadata` — header `X-Amzn-Bedrock-Request-Metadata` · `body` — JSON body
- **Returns (parsed)**: `InvokeModelWithResponseStreamResponse`
- **Returns (raw)**: `ApiResult[InvokeModelWithResponseStreamResponse, InvokeModelWithResponseStreamErrorBody]`
- **Error**: `InvokeModelWithResponseStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ModelTimeoutException` [408] · `ModelErrorException` [424] · `ModelNotReadyException` [429] · `InternalServerException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XAmznBedrockTraceOrStr` | `amazon_bedrock/models/enums/x_amzn_bedrock_trace.py` |
| `XAmznBedrockPerformanceConfigLatencyOrStr` | `amazon_bedrock/models/enums/x_amzn_bedrock_performance_config_latency.py` |
| `XAmznBedrockServiceTierOrStr` | `amazon_bedrock/models/enums/x_amzn_bedrock_service_tier.py` |
| `InvokeModelWithResponseStreamResponse` | `amazon_bedrock/models/invoke_model_with_response_stream_response.py` |
| `InvokeModelWithResponseStreamErrorBody` | `amazon_bedrock/errors/invoke_model_with_response_stream_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ModelTimeoutException` | `amazon_bedrock/models/model_timeout_exception.py` |
| `ModelErrorException` | `amazon_bedrock/models/model_error_exception.py` |
| `ModelNotReadyException` | `amazon_bedrock/models/model_not_ready_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |
| `ServiceUnavailableException` | `amazon_bedrock/models/service_unavailable_exception.py` |

