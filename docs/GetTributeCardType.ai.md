+++
title = "GetTributeCardType"
api_version = "101051"
category = "General"
+++

# GetTributeCardType

Returns the type of a tribute card based on its definition ID.

## Signature

```lua
GetTributeCardType(cardDefId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cardType | [TributeCardType|#TributeCardType] | The type of the tribute card. |

## Example

```lua
local cardType = GetTributeCardType(cardDefId)
