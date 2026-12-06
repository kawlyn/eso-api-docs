+++
title = "GetTributeCardDefeatCost"
api_version = "101051"
category = "General"
+++

# GetTributeCardDefeatCost

Returns the tribute resource type and quantity required to defeat a specific tribute card.

## Signature

```lua
GetTributeCardDefeatCost(*integer* _cardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resource | [TributeResource|#TributeResource] | The type of tribute resource required. |
| quantity | integer | The quantity of the resource required. |

## Example

```lua
local resource, quantity = GetTributeCardDefeatCost(cardDefId)
