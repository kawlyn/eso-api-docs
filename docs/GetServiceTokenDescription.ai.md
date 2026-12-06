+++
title = "GetServiceTokenDescription"
api_version = "101051"
category = "General"
+++

# GetServiceTokenDescription

Returns the description string for a specific service token type.

## Signature

```lua
GetServiceTokenDescription(*[ServiceTokenType|#ServiceTokenType]* _tokenType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tokenType | ServiceTokenType | The service token type to get the description for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tokenDescription | string | The description string for the specified token type. |

## Example

```lua
local tokenDescription = GetServiceTokenDescription(tokenType)
