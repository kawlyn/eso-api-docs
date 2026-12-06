+++
title = "IsActionSlotLocked"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsActionSlotLocked

Checks whether a specific action slot is locked for a given hotbar category.

## Signature

```lua
IsActionSlotLocked(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. Defaults to nil. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isLocked | bool | True if the slot is locked, false if unlocked. |

## Example

```lua
local isLocked = IsActionSlotLocked(1, HOTBAR_CATEGORY_MAIN)
