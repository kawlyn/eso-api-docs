+++
title = "IsActionSlotMutable"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsActionSlotMutable

Checks if the specified action slot can be modified based on the provided hotbar category.

## Signature

```lua
IsActionSlotMutable(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isMutable | bool | True if the slot can be modified, false otherwise. |

## Example

```lua
local isMutable = IsActionSlotMutable(1, HOTBAR_CATEGORY_MAIN)
