+++
title = "GetArmoryBuildSlotBoundId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetArmoryBuildSlotBoundId

Retrieves the ID of the action bound to a specific slot within an armory build.

## Signature

```lua
GetArmoryBuildSlotBoundId(luaindex buildIndex, luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory] hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the slot (e.g., Champion or Ability). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionId | integer | The ID of the bound action. |

## Example

```lua
local actionId = GetArmoryBuildSlotBoundId(buildIndex, slotIndex, HOTBAR_CATEGORY_CHAMPION)
