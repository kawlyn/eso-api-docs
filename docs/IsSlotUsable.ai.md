+++
title = "IsSlotUsable"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsSlotUsable

Checks whether the specified action slot is usable for the given hotbar category.

## Signature

```lua
IsSlotUsable(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The hotbar category to check. If nil, checks the default category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| useable | bool | True if the slot is usable, false otherwise. |

## Example

No examples found in call sites.
