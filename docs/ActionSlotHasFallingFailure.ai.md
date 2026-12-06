+++
title = "ActionSlotHasFallingFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasFallingFailure

Checks whether an action slot has a falling failure status.

## Signature

```lua
ActionSlotHasFallingFailure(luaindex actionSlotIndex, HotBarCategory|#HotBarCategory:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | Index of the action slot to check. |
| hotbarCategory | HotBarCategory|#HotBarCategory:nilable | Hotbar category to check, or nil for the current hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has a falling failure status, false otherwise. |

## Example

No examples found in call sites.
