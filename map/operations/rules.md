<!-- Generated file — do not edit; regenerated with the SDK. -->

# Rules — operations

Accessor: `client.rules` · Source: `amazon_bedrock/apis/rules.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rules.create_gateway_rule

- **Route**: `POST /gateways/{gatewayIdentifier}/rules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def create_gateway_rule(gateway_identifier: str, *, body: GatewaysRulesRequest | GatewaysRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateGatewayRuleResponse`
- **Returns (raw)**: `ApiResult[CreateGatewayRuleResponse, CreateGatewayRuleErrorBody]`
- **Error**: `CreateGatewayRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysRulesRequest` | `amazon_bedrock/models/gateways_rules_request.py` |
| `GatewaysRulesRequestDict` | `amazon_bedrock/models/gateways_rules_request.py` |
| `CreateGatewayRuleResponse` | `amazon_bedrock/models/create_gateway_rule_response.py` |
| `CreateGatewayRuleErrorBody` | `amazon_bedrock/errors/create_gateway_rule_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_bedrock/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rules.delete_gateway_rule

- **Route**: `DELETE /gateways/{gatewayIdentifier}/rules/{ruleId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def delete_gateway_rule(gateway_identifier: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `rule_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `rule_id` — path `ruleId`
- **Returns (parsed)**: `DeleteGatewayRuleResponse`
- **Returns (raw)**: `ApiResult[DeleteGatewayRuleResponse, DeleteGatewayRuleErrorBody]`
- **Error**: `DeleteGatewayRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGatewayRuleResponse` | `amazon_bedrock/models/delete_gateway_rule_response.py` |
| `DeleteGatewayRuleErrorBody` | `amazon_bedrock/errors/delete_gateway_rule_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rules.get_gateway_rule

- **Route**: `GET /gateways/{gatewayIdentifier}/rules/{ruleId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def get_gateway_rule(gateway_identifier: str, rule_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `rule_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `rule_id` — path `ruleId`
- **Returns (parsed)**: `GetGatewayRuleResponse`
- **Returns (raw)**: `ApiResult[GetGatewayRuleResponse, GetGatewayRuleErrorBody]`
- **Error**: `GetGatewayRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGatewayRuleResponse` | `amazon_bedrock/models/get_gateway_rule_response.py` |
| `GetGatewayRuleErrorBody` | `amazon_bedrock/errors/get_gateway_rule_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rules.list_gateway_rules

- **Route**: `GET /gateways/{gatewayIdentifier}/rules`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def list_gateway_rules(gateway_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListGatewayRulesResponse`
- **Returns (raw)**: `ApiResult[ListGatewayRulesResponse, ListGatewayRulesErrorBody]`
- **Error**: `ListGatewayRulesErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGatewayRulesResponse` | `amazon_bedrock/models/list_gateway_rules_response.py` |
| `ListGatewayRulesErrorBody` | `amazon_bedrock/errors/list_gateway_rules_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

### client.rules.update_gateway_rule

- **Route**: `PATCH /gateways/{gatewayIdentifier}/rules/{ruleId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_bedrock_browser_profiles_api`
- **Signature**: `def update_gateway_rule(gateway_identifier: str, rule_id: str, *, body: GatewaysRulesRequestUpdateGatewayRule | GatewaysRulesRequestUpdateGatewayRuleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `gateway_identifier`, `rule_id`
- **Params**: `gateway_identifier` — path `gatewayIdentifier` · `rule_id` — path `ruleId` · `body` — JSON body
- **Returns (parsed)**: `UpdateGatewayRuleResponse`
- **Returns (raw)**: `ApiResult[UpdateGatewayRuleResponse, UpdateGatewayRuleErrorBody]`
- **Error**: `UpdateGatewayRuleErrorBody` — **Case A (typed)**
- **Error arms**: `BedrockAgentcoreControlValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GatewaysRulesRequestUpdateGatewayRule` | `amazon_bedrock/models/gateways_rules_request_update_gateway_rule.py` |
| `GatewaysRulesRequestUpdateGatewayRuleDict` | `amazon_bedrock/models/gateways_rules_request_update_gateway_rule.py` |
| `UpdateGatewayRuleResponse` | `amazon_bedrock/models/update_gateway_rule_response.py` |
| `UpdateGatewayRuleErrorBody` | `amazon_bedrock/errors/update_gateway_rule_error.py` |
| `BedrockAgentcoreControlValidationException` | `amazon_bedrock/models/bedrock_agentcore_control_validation_exception.py` |
| `AccessDeniedException` | `amazon_bedrock/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_bedrock/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_bedrock/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_bedrock/models/throttling_exception.py` |
| `InternalServerException` | `amazon_bedrock/models/internal_server_exception.py` |

