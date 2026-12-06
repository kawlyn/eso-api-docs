+++
title = "GetTributeCardAcquireCost"
api_version = "101051"
category = "General"
+++

# GetTributeCardAcquireCost

Returns the resource type and quantity required to acquire a tribute card based on its definition ID.

## Signature

```lua
GetTributeCardAcquireCost(*integer* _cardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resource | [TributeResource|#TributeResource] | The type of tribute resource required. |
| quantity | integer | The amount of the resource required. |

## Example

```lua
local resourceType, quantity = GetTributeCardAcquireCost(cardDefId)
