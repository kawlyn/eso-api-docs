+++
title = "GetOutfitChangeFlatCost"
api_version = "101051"
category = "General"
+++

# GetOutfitChangeFlatCost

Returns the flat cost required to change an outfit.

## Signature

```lua
GetOutfitChangeFlatCost()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| flatCostStyleStones | integer | Returns the flat cost required to change an outfit. |

## Example

```lua
local OUTFIT_CHANGE_FLAT_COST = GetOutfitChangeFlatCost()
local slotsCost = 0
local flatCost = (slotsCost > 0) and OUTFIT_CHANGE_FLAT_COST or 0
