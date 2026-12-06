+++
title = "GetNumLastCraftingResultItemsAndPenalty"
api_version = "101051"
category = "General"
+++

# GetNumLastCraftingResultItemsAndPenalty

Returns the number of items gained from the last crafting attempt and a boolean indicating if a penalty was applied.

## Signature

```lua
GetNumLastCraftingResultItemsAndPenalty()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numItems | integer | The number of items gained from the last crafting attempt. |
| penaltyApplied | bool | Indicates whether a penalty was applied to the last crafting attempt. |

## Example

```lua
local numItemsGained = GetNumLastCraftingResultItemsAndPenalty()
local craftFailed = numItemsGained == 0
