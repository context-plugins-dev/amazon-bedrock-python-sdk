<!-- Generated file — do not edit; regenerated with the SDK. -->

# Executions — operations

Accessor: `client.executions` · Source: `amazon_bedrock/apis/executions.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.executions.get_flow_execution

- **Route**: `GET /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions/{executionIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_flow_execution(flow_identifier: str, flow_alias_identifier: str, execution_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `flow_alias_identifier`, `execution_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_alias_identifier` — path `flowAliasIdentifier` · `execution_identifier` — path `executionIdentifier`
- **Returns (parsed)**: `GetFlowExecutionResponse`
- **Returns (raw)**: `ApiResult[GetFlowExecutionResponse, GetFlowExecutionErrorBody]`
- **Error**: `GetFlowExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFlowExecutionResponse` | `amazon_bedrock/models/get_flow_execution_response.py` |
| `GetFlowExecutionErrorBody` | `amazon_bedrock/errors/get_flow_execution_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.executions.list_flow_executions

- **Route**: `GET /flows/{flowIdentifier}/executions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_flow_executions(flow_identifier: str, *, flow_alias_identifier: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_alias_identifier` — query `flowAliasIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListFlowExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListFlowExecutionsResponse, ListFlowExecutionsErrorBody]`
- **Error**: `ListFlowExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFlowExecutionsResponse` | `amazon_bedrock/models/list_flow_executions_response.py` |
| `ListFlowExecutionsErrorBody` | `amazon_bedrock/errors/list_flow_executions_error.py` |
| `ValidationException` | `amazon_bedrock/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |

### client.executions.start_flow_execution

- **Route**: `POST /flows/{flowIdentifier}/aliases/{flowAliasIdentifier}/executions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_flow_execution(flow_identifier: str, flow_alias_identifier: str, *, body: FlowsAliasesExecutionsRequest | FlowsAliasesExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `flow_identifier`, `flow_alias_identifier`
- **Params**: `flow_identifier` — path `flowIdentifier` · `flow_alias_identifier` — path `flowAliasIdentifier` · `body` — JSON body
- **Returns (parsed)**: `StartFlowExecutionResponse`
- **Returns (raw)**: `ApiResult[StartFlowExecutionResponse, StartFlowExecutionErrorBody]`
- **Error**: `StartFlowExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ServiceQuotaExceededException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `DependencyFailedException` [424] · `ThrottlingException` [429] · `BedrockAgentRuntimeInternalServerException` [500] · `BadGatewayException` [502] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FlowsAliasesExecutionsRequest` | `amazon_bedrock/models/flows_aliases_executions_request.py` |
| `FlowsAliasesExecutionsRequestDict` | `amazon_bedrock/models/flows_aliases_executions_request.py` |
| `StartFlowExecutionResponse` | `amazon_bedrock/models/start_flow_execution_response.py` |
| `StartFlowExecutionErrorBody` | `amazon_bedrock/errors/start_flow_execution_error.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `DependencyFailedException` | `amazon_bedrock/models/dependency_failed_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `BedrockAgentRuntimeInternalServerException` | `amazon_bedrock/models/bedrock_agent_runtime_internal_server_exception.py` |
| `BadGatewayException` | `amazon_bedrock/models/bad_gateway_exception.py` |

