<!-- Generated file — do not edit; regenerated with the SDK. -->

# Invocationsteps — operations

Accessor: `client.invocationsteps` · Source: `amazon_bedrock/apis/invocationsteps.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.invocationsteps.get_invocation_step

- **Route**: `POST /sessions/{sessionIdentifier}/invocationSteps/{invocationStepId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_invocation_step(invocation_step_id: str, session_identifier: str, *, body: SessionsInvocationStepsRequestGetInvocationStep | SessionsInvocationStepsRequestGetInvocationStepDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `invocation_step_id`, `session_identifier`
- **Params**: `invocation_step_id` — path `invocationStepId` · `session_identifier` — path `sessionIdentifier` · `body` — JSON body
- **Returns (parsed)**: `GetInvocationStepResponse`
- **Returns (raw)**: `ApiResult[GetInvocationStepResponse, GetInvocationStepErrorBody]`
- **Error**: `GetInvocationStepErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SessionsInvocationStepsRequestGetInvocationStep` | `amazon_bedrock/models/sessions_invocation_steps_request_get_invocation_step.py` |
| `SessionsInvocationStepsRequestGetInvocationStepDict` | `amazon_bedrock/models/sessions_invocation_steps_request_get_invocation_step.py` |
| `GetInvocationStepResponse` | `amazon_bedrock/models/get_invocation_step_response.py` |
| `GetInvocationStepErrorBody` | `amazon_bedrock/errors/get_invocation_step_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.invocationsteps.list_invocation_steps

- **Route**: `POST /sessions/{sessionIdentifier}/invocationSteps/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_invocation_steps(session_identifier: str, *, next_token: str | None = None, max_results: int | None = None, body: SessionsInvocationStepsRequestListInvocationSteps | SessionsInvocationStepsRequestListInvocationStepsDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_identifier`
- **Params**: `session_identifier` — path `sessionIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListInvocationStepsResponse`
- **Returns (raw)**: `ApiResult[ListInvocationStepsResponse, ListInvocationStepsErrorBody]`
- **Error**: `ListInvocationStepsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SessionsInvocationStepsRequestListInvocationSteps` | `amazon_bedrock/models/sessions_invocation_steps_request_list_invocation_steps.py` |
| `SessionsInvocationStepsRequestListInvocationStepsDict` | `amazon_bedrock/models/sessions_invocation_steps_request_list_invocation_steps.py` |
| `ListInvocationStepsResponse` | `amazon_bedrock/models/list_invocation_steps_response.py` |
| `ListInvocationStepsErrorBody` | `amazon_bedrock/errors/list_invocation_steps_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.invocationsteps.put_invocation_step

- **Route**: `PUT /sessions/{sessionIdentifier}/invocationSteps/`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_invocation_step(session_identifier: str, *, body: SessionsInvocationStepsRequest | SessionsInvocationStepsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `session_identifier`
- **Params**: `session_identifier` — path `sessionIdentifier` · `body` — JSON body
- **Returns (parsed)**: `PutInvocationStepResponse`
- **Returns (raw)**: `ApiResult[PutInvocationStepResponse, PutInvocationStepErrorBody]`
- **Error**: `PutInvocationStepErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SessionsInvocationStepsRequest` | `amazon_bedrock/models/sessions_invocation_steps_request.py` |
| `SessionsInvocationStepsRequestDict` | `amazon_bedrock/models/sessions_invocation_steps_request.py` |
| `PutInvocationStepResponse` | `amazon_bedrock/models/put_invocation_step_response.py` |
| `PutInvocationStepErrorBody` | `amazon_bedrock/errors/put_invocation_step_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

