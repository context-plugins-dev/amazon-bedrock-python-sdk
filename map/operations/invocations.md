<!-- Generated file — do not edit; regenerated with the SDK. -->

# Invocations — operations

Accessor: `client.invocations` · Source: `amazon_bedrock/apis/invocations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.invocations.create_invocation

- **Route**: `PUT /sessions/{sessionIdentifier}/invocations/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_invocation(session_identifier: str, *, body: SessionsInvocationsRequest | SessionsInvocationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_identifier`
- **Params**: `session_identifier` — path `sessionIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateInvocationResponse`
- **Returns (raw)**: `ApiResult[CreateInvocationResponse, CreateInvocationErrorBody]`
- **Error**: `CreateInvocationErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SessionsInvocationsRequest` | `amazon_bedrock/models/sessions_invocations_request.py` |
| `SessionsInvocationsRequestDict` | `amazon_bedrock/models/sessions_invocations_request.py` |
| `CreateInvocationResponse` | `amazon_bedrock/models/create_invocation_response.py` |
| `CreateInvocationErrorBody` | `amazon_bedrock/errors/create_invocation_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.invocations.get_agent_card

- **Route**: `GET /runtimes/{agentRuntimeArn}/invocations/.well-known/agent-card.json`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_agent_card(agent_runtime_arn: str, *, qualifier: str | None = None, x_amzn_bedrock_agent_core_runtime_session_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_arn`
- **Params**: `agent_runtime_arn` — path `agentRuntimeArn` · `qualifier` — query · `x_amzn_bedrock_agent_core_runtime_session_id` — header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id`
- **Returns (parsed)**: `GetAgentCardResponse`
- **Returns (raw)**: `ApiResult[GetAgentCardResponse, GetAgentCardErrorBody]`
- **Error**: `GetAgentCardErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RetryableConflictException` [409] · `RuntimeClientError` [424] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAgentCardResponse` | `amazon_bedrock/models/get_agent_card_response.py` |
| `GetAgentCardErrorBody` | `amazon_bedrock/errors/get_agent_card_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `RetryableConflictException` | `amazon_bedrock/models/retryable_conflict_exception.py` |
| `RuntimeClientError` | `amazon_bedrock/models/runtime_client_error.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.invocations.invoke_agent_runtime

- **Route**: `POST /runtimes/{agentRuntimeArn}/invocations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def invoke_agent_runtime(agent_runtime_arn: str, *, qualifier: str | None = None, account_id: str | None = None, accept: str | None = None, mcp_session_id: str | None = None, x_amzn_bedrock_agent_core_runtime_session_id: str | None = None, mcp_protocol_version: str | None = None, mcp_method: str | None = None, mcp_name: str | None = None, x_amzn_bedrock_agent_core_runtime_user_id: str | None = None, x_amzn_trace_id: str | None = None, traceparent: str | None = None, tracestate: str | None = None, baggage: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `agent_runtime_arn`
- **Params**: `agent_runtime_arn` — path `agentRuntimeArn` · `qualifier` — query · `account_id` — query `accountId` · `accept` — header `Accept` · `mcp_session_id` — header `Mcp-Session-Id` · `x_amzn_bedrock_agent_core_runtime_session_id` — header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` · `mcp_protocol_version` — header `Mcp-Protocol-Version` · `mcp_method` — header `Mcp-Method` · `mcp_name` — header `Mcp-Name` · `x_amzn_bedrock_agent_core_runtime_user_id` — header `X-Amzn-Bedrock-AgentCore-Runtime-User-Id` · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `traceparent` — header · `tracestate` — header · `baggage` — header · `body` — JSON body
- **Returns (parsed)**: `InvokeAgentRuntimeResponse`
- **Returns (raw)**: `ApiResult[InvokeAgentRuntimeResponse, InvokeAgentRuntimeErrorBody]`
- **Error**: `InvokeAgentRuntimeErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RetryableConflictException` [409] · `RuntimeClientError` [424] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InvokeAgentRuntimeResponse` | `amazon_bedrock/models/invoke_agent_runtime_response.py` |
| `InvokeAgentRuntimeErrorBody` | `amazon_bedrock/errors/invoke_agent_runtime_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `RetryableConflictException` | `amazon_bedrock/models/retryable_conflict_exception.py` |
| `RuntimeClientError` | `amazon_bedrock/models/runtime_client_error.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.invocations.list_invocations

- **Route**: `POST /sessions/{sessionIdentifier}/invocations/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_invocations(session_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_identifier`
- **Params**: `session_identifier` — path `sessionIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListInvocationsResponse`
- **Returns (raw)**: `ApiResult[ListInvocationsResponse, ListInvocationsErrorBody]`
- **Error**: `ListInvocationsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListInvocationsResponse` | `amazon_bedrock/models/list_invocations_response.py` |
| `ListInvocationsErrorBody` | `amazon_bedrock/errors/list_invocations_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

