+++
title = "GetCostToCraftSmithingItem"
api_version = "101051"
category = "General"
+++

# GetCostToCraftSmithingItem

Calculates the gold cost required to craft a smithing item based on the provided crafting parameters.

## Signature

```lua
GetCostToCraftSmithingItem(luaindex patternIndex, luaindex materialIndex, integer materialQuantity, integer itemStyleId, luaindex traitIndex, bool useUniversalStyleItem, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | None |
| materialIndex | luaindex | None |
| materialQuantity | integer | None |
| itemStyleId | integer | None |
| traitIndex | luaindex | None |
| useUniversalStyleItem | bool | None |
| numIterations | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The calculated gold cost. |

## Example

```lua
local cost = GetCostToCraftSmithingItem(self.creationPanel:GetAllCraftingParameters())
