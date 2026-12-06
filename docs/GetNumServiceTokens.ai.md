+++
title = "GetNumServiceTokens"
api_version = "101051"
category = "General"
+++

# GetNumServiceTokens

Returns the number of service tokens of the specified type.

## Signature

```lua
GetNumServiceTokens(*[ServiceTokenType|#ServiceTokenType]* _tokenType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tokenType | [ServiceTokenType|#ServiceTokenType] | The type of service token to count. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numTokens | integer | The number of available tokens of the specified type. |

## Example

```lua
local numTokens = GetNumServiceTokens(SERVICE_TOKEN_NAME_CHANGE)
