+++
title = "GetOutfitStyleCost"
api_version = "101051"
category = "General"
+++

# GetOutfitStyleCost

Returns the gold cost and a boolean indicating if the outfit style is free.

## Signature

```lua
GetOutfitStyleCost(*integer* _outfitStyleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitStyleId | integer | The ID of the outfit style. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| goldCost | integer | The cost in gold. |
| isFree | bool | True if the cost is free. |

## Example

```lua
local outfitStyleId = 12345
local applyCost, isFree = GetOutfitStyleCost(outfitStyleId)
if isFree then
    applyCost = 0
end
local applyCostString = ZO_Currency_FormatGamepad(CURT_MONEY, applyCost, ZO_CURRENCY_FORMAT_AMOUNT_ICON)
