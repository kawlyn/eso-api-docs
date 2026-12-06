+++
title = "ActionSlotHasSubzoneFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasSubzoneFailure

Returns whether the specified action slot is disabled due to a subzone restriction.

## Signature

```lua
ActionSlotHasSubzoneFailure(luaindex actionSlotIndex, HotBarCategory|#HotBarCategory:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | Index of the action slot to check. |
| hotbarCategory | HotBarCategory|#HotBarCategory:nilable | Hotbar category to check, or nil for the current hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot is disabled due to a subzone restriction, false otherwise. |

## Example

No examples found in call sites.
