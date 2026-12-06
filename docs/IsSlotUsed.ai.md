+++
title = "IsSlotUsed"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsSlotUsed

Checks whether a specific slot on the action bar or quickslot is currently occupied by an ability or item.

## Signature

```lua
IsSlotUsed(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar (e.g., Main, Companion, Utility). If nil, defaults to the player's current hotbar category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| used | bool | True if the slot is occupied, false if empty. |

## Example

```lua
local isSlotUsed = IsSlotUsed(1, HOTBAR_CATEGORY_MAIN)
if isSlotUsed then
    print("Slot 1 is occupied.")
end
