+++
title = "GetSlotItemCount"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetSlotItemCount

Retrieves the stack count of an item in a specific slot on the action bar or quickslot wheel.

## Signature

```lua
GetSlotItemCount(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the slot on the action bar or quickslot wheel. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar (e.g., main, off-hand, utility wheel). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer:nilable | The number of items in the slot, or nil if the slot does not contain an item. |

## Example

```lua
local count = GetSlotItemCount(slotId, hotbarCategory)
