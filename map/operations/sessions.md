<!-- Generated file — do not edit; regenerated with the SDK. -->

# Sessions — operations

Accessor: `client.sessions` · Source: `amazon_bedrock/apis/sessions.py` · 19 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sessions.create_session

- **Route**: `PUT /sessions/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_session(*, body: SessionsRequest | SessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSessionResponse`
- **Returns (raw)**: `ApiResult[CreateSessionResponse, CreateSessionErrorBody]`
- **Error**: `CreateSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SessionsRequest` | `amazon_bedrock/models/sessions_request.py` |
| `SessionsRequestDict` | `amazon_bedrock/models/sessions_request.py` |
| `CreateSessionResponse` | `amazon_bedrock/models/create_session_response.py` |
| `CreateSessionErrorBody` | `amazon_bedrock/errors/create_session_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.sessions.delete_capacity_provider_session

- **Route**: `DELETE /capacity-providers/{capacityProviderId}/sessions/{sessionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_capacity_provider_session(capacity_provider_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `capacity_provider_id`, `session_id`
- **Params**: `capacity_provider_id` — path `capacityProviderId` · `session_id` — path `sessionId`
- **Returns (parsed)**: `DeleteCapacityProviderSessionResponse`
- **Returns (raw)**: `ApiResult[DeleteCapacityProviderSessionResponse, DeleteCapacityProviderSessionErrorBody]`
- **Error**: `DeleteCapacityProviderSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCapacityProviderSessionResponse` | `amazon_bedrock/models/delete_capacity_provider_session_response.py` |
| `DeleteCapacityProviderSessionErrorBody` | `amazon_bedrock/errors/delete_capacity_provider_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.delete_session

- **Route**: `DELETE /sessions/{sessionIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_session(session_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_identifier`
- **Params**: `session_identifier` — path `sessionIdentifier`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSessionErrorBody]`
- **Error**: `DeleteSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSessionErrorBody` | `amazon_bedrock/errors/delete_session_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.sessions.end_session

- **Route**: `PATCH /sessions/{sessionIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def end_session(session_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_identifier`
- **Params**: `session_identifier` — path `sessionIdentifier`
- **Returns (parsed)**: `EndSessionResponse`
- **Returns (raw)**: `ApiResult[EndSessionResponse, EndSessionErrorBody]`
- **Error**: `EndSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EndSessionResponse` | `amazon_bedrock/models/end_session_response.py` |
| `EndSessionErrorBody` | `amazon_bedrock/errors/end_session_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.sessions.get_browser_session

- **Route**: `GET /browsers/{browserIdentifier}/sessions/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_browser_session(browser_identifier: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `browser_identifier`, `session_id`
- **Params**: `browser_identifier` — path `browserIdentifier` · `session_id` — query `sessionId`
- **Returns (parsed)**: `GetBrowserSessionResponse`
- **Returns (raw)**: `ApiResult[GetBrowserSessionResponse, GetBrowserSessionErrorBody]`
- **Error**: `GetBrowserSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBrowserSessionResponse` | `amazon_bedrock/models/get_browser_session_response.py` |
| `GetBrowserSessionErrorBody` | `amazon_bedrock/errors/get_browser_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.get_code_interpreter_session

- **Route**: `GET /code-interpreters/{codeInterpreterIdentifier}/sessions/get`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_code_interpreter_session(code_interpreter_identifier: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `code_interpreter_identifier`, `session_id`
- **Params**: `code_interpreter_identifier` — path `codeInterpreterIdentifier` · `session_id` — query `sessionId`
- **Returns (parsed)**: `GetCodeInterpreterSessionResponse`
- **Returns (raw)**: `ApiResult[GetCodeInterpreterSessionResponse, GetCodeInterpreterSessionErrorBody]`
- **Error**: `GetCodeInterpreterSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCodeInterpreterSessionResponse` | `amazon_bedrock/models/get_code_interpreter_session_response.py` |
| `GetCodeInterpreterSessionErrorBody` | `amazon_bedrock/errors/get_code_interpreter_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.get_session

- **Route**: `GET /sessions/{sessionIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_session(session_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_identifier`
- **Params**: `session_identifier` — path `sessionIdentifier`
- **Returns (parsed)**: `GetSessionResponse`
- **Returns (raw)**: `ApiResult[GetSessionResponse, GetSessionErrorBody]`
- **Error**: `GetSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSessionResponse` | `amazon_bedrock/models/get_session_response.py` |
| `GetSessionErrorBody` | `amazon_bedrock/errors/get_session_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.sessions.invoke_browser

- **Route**: `POST /browsers/{browserIdentifier}/sessions/invoke`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def invoke_browser(browser_identifier: str, x_amzn_browser_session_id: str, *, body: BrowsersSessionsInvokeRequest | BrowsersSessionsInvokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `browser_identifier`, `x_amzn_browser_session_id`
- **Params**: `browser_identifier` — path `browserIdentifier` · `x_amzn_browser_session_id` — header `x-amzn-browser-session-id` · `body` — JSON body
- **Returns (parsed)**: `InvokeBrowserResponse`
- **Returns (raw)**: `ApiResult[InvokeBrowserResponse, InvokeBrowserErrorBody]`
- **Error**: `InvokeBrowserErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowsersSessionsInvokeRequest` | `amazon_bedrock/models/browsers_sessions_invoke_request.py` |
| `BrowsersSessionsInvokeRequestDict` | `amazon_bedrock/models/browsers_sessions_invoke_request.py` |
| `InvokeBrowserResponse` | `amazon_bedrock/models/invoke_browser_response.py` |
| `InvokeBrowserErrorBody` | `amazon_bedrock/errors/invoke_browser_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.list_browser_sessions

- **Route**: `POST /browsers/{browserIdentifier}/sessions/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_browser_sessions(browser_identifier: str, *, body: BrowsersSessionsListRequest | BrowsersSessionsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `browser_identifier`
- **Params**: `browser_identifier` — path `browserIdentifier` · `body` — JSON body
- **Returns (parsed)**: `ListBrowserSessionsResponse`
- **Returns (raw)**: `ApiResult[ListBrowserSessionsResponse, ListBrowserSessionsErrorBody]`
- **Error**: `ListBrowserSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowsersSessionsListRequest` | `amazon_bedrock/models/browsers_sessions_list_request.py` |
| `BrowsersSessionsListRequestDict` | `amazon_bedrock/models/browsers_sessions_list_request.py` |
| `ListBrowserSessionsResponse` | `amazon_bedrock/models/list_browser_sessions_response.py` |
| `ListBrowserSessionsErrorBody` | `amazon_bedrock/errors/list_browser_sessions_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.list_code_interpreter_sessions

- **Route**: `POST /code-interpreters/{codeInterpreterIdentifier}/sessions/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_code_interpreter_sessions(code_interpreter_identifier: str, *, body: CodeInterpretersSessionsListRequest | CodeInterpretersSessionsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `code_interpreter_identifier`
- **Params**: `code_interpreter_identifier` — path `codeInterpreterIdentifier` · `body` — JSON body
- **Returns (parsed)**: `ListCodeInterpreterSessionsResponse`
- **Returns (raw)**: `ApiResult[ListCodeInterpreterSessionsResponse, ListCodeInterpreterSessionsErrorBody]`
- **Error**: `ListCodeInterpreterSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodeInterpretersSessionsListRequest` | `amazon_bedrock/models/code_interpreters_sessions_list_request.py` |
| `CodeInterpretersSessionsListRequestDict` | `amazon_bedrock/models/code_interpreters_sessions_list_request.py` |
| `ListCodeInterpreterSessionsResponse` | `amazon_bedrock/models/list_code_interpreter_sessions_response.py` |
| `ListCodeInterpreterSessionsErrorBody` | `amazon_bedrock/errors/list_code_interpreter_sessions_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.list_events

- **Route**: `POST /memories/{memoryId}/actor/{actorId}/sessions/{sessionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_events(memory_id: str, session_id: str, actor_id: str, *, body: MemoriesActorSessionsSessionIdRequest | MemoriesActorSessionsSessionIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`, `session_id`, `actor_id`
- **Params**: `memory_id` — path `memoryId` · `session_id` — path `sessionId` · `actor_id` — path `actorId` · `body` — JSON body
- **Returns (parsed)**: `ListEventsOutput`
- **Returns (raw)**: `ApiResult[ListEventsOutput, ListEventsErrorBody]`
- **Error**: `ListEventsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesActorSessionsSessionIdRequest` | `amazon_bedrock/models/memories_actor_sessions_session_id_request.py` |
| `MemoriesActorSessionsSessionIdRequestDict` | `amazon_bedrock/models/memories_actor_sessions_session_id_request.py` |
| `ListEventsOutput` | `amazon_bedrock/models/list_events_output.py` |
| `ListEventsErrorBody` | `amazon_bedrock/errors/list_events_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.sessions.list_sessions

- **Route**: `POST /sessions/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_sessions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSessionsResponse`
- **Returns (raw)**: `ApiResult[ListSessionsResponse, ListSessionsErrorBody]`
- **Error**: `ListSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSessionsResponse` | `amazon_bedrock/models/list_sessions_response.py` |
| `ListSessionsErrorBody` | `amazon_bedrock/errors/list_sessions_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.sessions.list_sessions_amazon_bedrock_sessions_api

- **Route**: `POST /memories/{memoryId}/actor/{actorId}/sessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_sessions_amazon_bedrock_sessions_api(memory_id: str, actor_id: str, *, body: MemoriesActorSessionsRequest | MemoriesActorSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`, `actor_id`
- **Params**: `memory_id` — path `memoryId` · `actor_id` — path `actorId` · `body` — JSON body
- **Returns (parsed)**: `ListSessionsOutput`
- **Returns (raw)**: `ApiResult[ListSessionsOutput, ListSessionsAmazonBedrockSessionsApiErrorBody]`
- **Error**: `ListSessionsAmazonBedrockSessionsApiErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesActorSessionsRequest` | `amazon_bedrock/models/memories_actor_sessions_request.py` |
| `MemoriesActorSessionsRequestDict` | `amazon_bedrock/models/memories_actor_sessions_request.py` |
| `ListSessionsOutput` | `amazon_bedrock/models/list_sessions_output.py` |
| `ListSessionsAmazonBedrockSessionsApiErrorBody` | `amazon_bedrock/errors/list_sessions_amazon_bedrock_sessions_api_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.sessions.start_browser_session

- **Route**: `PUT /browsers/{browserIdentifier}/sessions/start`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_browser_session(browser_identifier: str, *, x_amzn_trace_id: str | None = None, traceparent: str | None = None, body: BrowsersSessionsStartRequest | BrowsersSessionsStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `browser_identifier`
- **Params**: `browser_identifier` — path `browserIdentifier` · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `traceparent` — header · `body` — JSON body
- **Returns (parsed)**: `StartBrowserSessionResponse`
- **Returns (raw)**: `ApiResult[StartBrowserSessionResponse, StartBrowserSessionErrorBody]`
- **Error**: `StartBrowserSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowsersSessionsStartRequest` | `amazon_bedrock/models/browsers_sessions_start_request.py` |
| `BrowsersSessionsStartRequestDict` | `amazon_bedrock/models/browsers_sessions_start_request.py` |
| `StartBrowserSessionResponse` | `amazon_bedrock/models/start_browser_session_response.py` |
| `StartBrowserSessionErrorBody` | `amazon_bedrock/errors/start_browser_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.start_code_interpreter_session

- **Route**: `PUT /code-interpreters/{codeInterpreterIdentifier}/sessions/start`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_code_interpreter_session(code_interpreter_identifier: str, *, x_amzn_trace_id: str | None = None, traceparent: str | None = None, body: CodeInterpretersSessionsStartRequest | CodeInterpretersSessionsStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `code_interpreter_identifier`
- **Params**: `code_interpreter_identifier` — path `codeInterpreterIdentifier` · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `traceparent` — header · `body` — JSON body
- **Returns (parsed)**: `StartCodeInterpreterSessionResponse`
- **Returns (raw)**: `ApiResult[StartCodeInterpreterSessionResponse, StartCodeInterpreterSessionErrorBody]`
- **Error**: `StartCodeInterpreterSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodeInterpretersSessionsStartRequest` | `amazon_bedrock/models/code_interpreters_sessions_start_request.py` |
| `CodeInterpretersSessionsStartRequestDict` | `amazon_bedrock/models/code_interpreters_sessions_start_request.py` |
| `StartCodeInterpreterSessionResponse` | `amazon_bedrock/models/start_code_interpreter_session_response.py` |
| `StartCodeInterpreterSessionErrorBody` | `amazon_bedrock/errors/start_code_interpreter_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.stop_browser_session

- **Route**: `PUT /browsers/{browserIdentifier}/sessions/stop`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_browser_session(browser_identifier: str, session_id: str, *, x_amzn_trace_id: str | None = None, traceparent: str | None = None, body: BrowsersSessionsStopRequest | BrowsersSessionsStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `browser_identifier`, `session_id`
- **Params**: `browser_identifier` — path `browserIdentifier` · `session_id` — query `sessionId` · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `traceparent` — header · `body` — JSON body
- **Returns (parsed)**: `StopBrowserSessionResponse`
- **Returns (raw)**: `ApiResult[StopBrowserSessionResponse, StopBrowserSessionErrorBody]`
- **Error**: `StopBrowserSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowsersSessionsStopRequest` | `amazon_bedrock/models/browsers_sessions_stop_request.py` |
| `BrowsersSessionsStopRequestDict` | `amazon_bedrock/models/browsers_sessions_stop_request.py` |
| `StopBrowserSessionResponse` | `amazon_bedrock/models/stop_browser_session_response.py` |
| `StopBrowserSessionErrorBody` | `amazon_bedrock/errors/stop_browser_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.stop_code_interpreter_session

- **Route**: `PUT /code-interpreters/{codeInterpreterIdentifier}/sessions/stop`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_code_interpreter_session(code_interpreter_identifier: str, session_id: str, *, x_amzn_trace_id: str | None = None, traceparent: str | None = None, body: CodeInterpretersSessionsStopRequest | CodeInterpretersSessionsStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `code_interpreter_identifier`, `session_id`
- **Params**: `code_interpreter_identifier` — path `codeInterpreterIdentifier` · `session_id` — query `sessionId` · `x_amzn_trace_id` — header `X-Amzn-Trace-Id` · `traceparent` — header · `body` — JSON body
- **Returns (parsed)**: `StopCodeInterpreterSessionResponse`
- **Returns (raw)**: `ApiResult[StopCodeInterpreterSessionResponse, StopCodeInterpreterSessionErrorBody]`
- **Error**: `StopCodeInterpreterSessionErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CodeInterpretersSessionsStopRequest` | `amazon_bedrock/models/code_interpreters_sessions_stop_request.py` |
| `CodeInterpretersSessionsStopRequestDict` | `amazon_bedrock/models/code_interpreters_sessions_stop_request.py` |
| `StopCodeInterpreterSessionResponse` | `amazon_bedrock/models/stop_code_interpreter_session_response.py` |
| `StopCodeInterpreterSessionErrorBody` | `amazon_bedrock/errors/stop_code_interpreter_session_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.update_browser_stream

- **Route**: `PUT /browsers/{browserIdentifier}/sessions/streams/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_browser_stream(browser_identifier: str, session_id: str, *, body: BrowsersSessionsStreamsUpdateRequest | BrowsersSessionsStreamsUpdateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `browser_identifier`, `session_id`
- **Params**: `browser_identifier` — path `browserIdentifier` · `session_id` — query `sessionId` · `body` — JSON body
- **Returns (parsed)**: `UpdateBrowserStreamResponse`
- **Returns (raw)**: `ApiResult[UpdateBrowserStreamResponse, UpdateBrowserStreamErrorBody]`
- **Error**: `UpdateBrowserStreamErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BrowsersSessionsStreamsUpdateRequest` | `amazon_bedrock/models/browsers_sessions_streams_update_request.py` |
| `BrowsersSessionsStreamsUpdateRequestDict` | `amazon_bedrock/models/browsers_sessions_streams_update_request.py` |
| `UpdateBrowserStreamResponse` | `amazon_bedrock/models/update_browser_stream_response.py` |
| `UpdateBrowserStreamErrorBody` | `amazon_bedrock/errors/update_browser_stream_error.py` |
| `BedrockAgentcoreValidationException` | `amazon_bedrock/models/bedrock_agentcore_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.sessions.update_session

- **Route**: `PUT /sessions/{sessionIdentifier}/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_session(session_identifier: str, *, body: SessionsRequestUpdateSession | SessionsRequestUpdateSessionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_identifier`
- **Params**: `session_identifier` — path `sessionIdentifier` · `body` — JSON body
- **Returns (parsed)**: `UpdateSessionResponse`
- **Returns (raw)**: `ApiResult[UpdateSessionResponse, UpdateSessionErrorBody]`
- **Error**: `UpdateSessionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SessionsRequestUpdateSession` | `amazon_bedrock/models/sessions_request_update_session.py` |
| `SessionsRequestUpdateSessionDict` | `amazon_bedrock/models/sessions_request_update_session.py` |
| `UpdateSessionResponse` | `amazon_bedrock/models/update_session_response.py` |
| `UpdateSessionErrorBody` | `amazon_bedrock/errors/update_session_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

