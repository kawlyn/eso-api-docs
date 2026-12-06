+++
title = "GetMaxIterationsPossibleForSmithingItem"
api_version = "101051"
category = "General"
+++

# GetMaxIterationsPossibleForSmithingItem

Calculates the maximum number of times an item can be crafted based on the provided smithing parameters and returns the count along with a result code indicating why crafting might be limited.

## Signature

```lua
GetMaxIterationsPossibleForSmithingItem(luaindex patternIndex, luaindex materialIndex, integer materialQuantity, integer itemStyleId, luaindex traitIndex, bool useUniversalStyleItem)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | The index of the crafting pattern. |
| materialIndex | luaindex | The index of the material. |
| materialQuantity | integer | The quantity of material. |
| itemStyleId | integer | The ID of the item style. |
| traitIndex | luaindex | The index of the trait. |
| useUniversalStyleItem | bool | Whether to use a universal style item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numIterations | integer | The maximum number of iterations possible. |
| limitReason | [TradeskillResult|#TradeskillResult] | The result code indicating why crafting is limited. |

## Example

```lua
local numIterations, limitReason = GetMaxIterationsPossibleForSmithingItem(1, 2, 100, 0, 3, false)
