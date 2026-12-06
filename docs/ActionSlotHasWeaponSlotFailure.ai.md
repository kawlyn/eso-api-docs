+++
title = "ActionSlotHasWeaponSlotFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasWeaponSlotFailure

Checks whether an action slot has a weapon slot failure.

## Signature

```lua
ActionSlotHasWeaponSlotFailure(luaindex actionSlotIndex, HotBarCategory|#HotBarCategory:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | Index of the action slot to check. |
| hotbarCategory | HotBarCategory|#HotBarCategory:nilable | Hotbar category to check, or nil for the current hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has a weapon slot failure, false otherwise. |

## Example

No examples found in call sites.
