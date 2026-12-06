+++
title = "IsSlotToggled"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsSlotToggled

Checks whether a specific slot on a hotbar is currently toggled on.

## Signature

```lua
IsSlotToggled(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| toggledOn | bool | True if the slot is toggled on, false otherwise. |

## Example

```lua
local slotNum = 1
local hotbarCategory = HOTBAR_CATEGORY_MAIN
if IsSlotToggled(slotNum, hotbarCategory) then
    print("Slot is toggled on")
else
    print("Slot is toggled off")
end
