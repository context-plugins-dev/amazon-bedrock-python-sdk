<!-- Generated file — do not edit; regenerated with the SDK. -->

# Events — operations

Accessor: `client.events` · Source: `amazon_bedrock/apis/events.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.events.create_event

- **Route**: `POST /memories/{memoryId}/events`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_event(memory_id: str, *, body: MemoriesEventsRequest | MemoriesEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`
- **Params**: `memory_id` — path `memoryId` · `body` — JSON body
- **Returns (parsed)**: `CreateEventOutput`
- **Returns (raw)**: `ApiResult[CreateEventOutput, CreateEventErrorBody]`
- **Error**: `CreateEventErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `RetryableConflictException` [409] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemoriesEventsRequest` | `amazon_bedrock/models/memories_events_request.py` |
| `MemoriesEventsRequestDict` | `amazon_bedrock/models/memories_events_request.py` |
| `CreateEventOutput` | `amazon_bedrock/models/create_event_output.py` |
| `CreateEventErrorBody` | `amazon_bedrock/errors/create_event_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `RetryableConflictException` | `amazon_bedrock/models/retryable_conflict_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.events.delete_event

- **Route**: `DELETE /memories/{memoryId}/actor/{actorId}/sessions/{sessionId}/events/{eventId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_event(memory_id: str, session_id: str, event_id: str, actor_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`, `session_id`, `event_id`, `actor_id`
- **Params**: `memory_id` — path `memoryId` · `session_id` — path `sessionId` · `event_id` — path `eventId` · `actor_id` — path `actorId`
- **Returns (parsed)**: `DeleteEventOutput`
- **Returns (raw)**: `ApiResult[DeleteEventOutput, DeleteEventErrorBody]`
- **Error**: `DeleteEventErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEventOutput` | `amazon_bedrock/models/delete_event_output.py` |
| `DeleteEventErrorBody` | `amazon_bedrock/errors/delete_event_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.events.get_event

- **Route**: `GET /memories/{memoryId}/actor/{actorId}/sessions/{sessionId}/events/{eventId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_event(memory_id: str, session_id: str, actor_id: str, event_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `memory_id`, `session_id`, `actor_id`, `event_id`
- **Params**: `memory_id` — path `memoryId` · `session_id` — path `sessionId` · `actor_id` — path `actorId` · `event_id` — path `eventId`
- **Returns (parsed)**: `GetEventOutput`
- **Returns (raw)**: `ApiResult[GetEventOutput, GetEventErrorBody]`
- **Error**: `GetEventErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidInputException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottledException` [429] · `ServiceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEventOutput` | `amazon_bedrock/models/get_event_output.py` |
| `GetEventErrorBody` | `amazon_bedrock/errors/get_event_error.py` |
| `InvalidInputException` | `amazon_bedrock/models/invalid_input_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottledException` | `amazon_bedrock/models/throttled_exception.py` |
| `ServiceException` | `amazon_bedrock/models/service_exception.py` |

### client.events.list_flow_execution_events

- **Route**: `GET /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}/events`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_flow_execution_events(flow_identifier: str, flow_alias_identifier: str, execution_identifier: str, event_type: EventTypeOrStr, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `flow_alias_identifier`, `execution_identifier`, `event_type`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_alias_identifier` — path `flowAliasIdentifier` · `execution_identifier` — path `executionIdentifier` · `event_type` — query `eventType` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFlowExecutionEventsResponse`
- **Returns (raw)**: `ApiResult[ListFlowExecutionEventsResponse, ListFlowExecutionEventsErrorBody]`
- **Error**: `ListFlowExecutionEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventTypeOrStr` | `amazon_bedrock/models/enums/event_type.py` |
| `ListFlowExecutionEventsResponse` | `amazon_bedrock/models/list_flow_execution_events_response.py` |
| `ListFlowExecutionEventsErrorBody` | `amazon_bedrock/errors/list_flow_execution_events_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

