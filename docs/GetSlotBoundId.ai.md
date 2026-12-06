+++
title = "GetSlotBoundId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotBoundId

Retrieves the ID of the item or ability bound to a specific slot on a hotbar.

## Signature

```lua
GetSlotBoundId(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the slot on the hotbar. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. Defaults to the player's active hotbar if nil. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionId | integer | The ID of the item or ability bound to the slot. |

## Example

```lua
local slotIndex = 1
local hotbarCategory = HOTBAR_CATEGORY_MAIN
local boundId = GetSlotBoundId(slotIndex, hotbarCategory)
print("Bound ID: " .. boundId)
