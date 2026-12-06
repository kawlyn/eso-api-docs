+++
title = "GetRequiredChampionDisciplineIdForSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetRequiredChampionDisciplineIdForSlot

Returns the ID of the champion discipline required for a specific action slot on the hotbar.

## Signature

```lua
GetRequiredChampionDisciplineIdForSlot(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory] hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot on the hotbar. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar (e.g., Champion). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredDisciplineId | integer | The ID of the champion discipline required for the slot. |

## Example

```lua
local disciplineId = GetRequiredChampionDisciplineIdForSlot(1, HOTBAR_CATEGORY_CHAMPION)
