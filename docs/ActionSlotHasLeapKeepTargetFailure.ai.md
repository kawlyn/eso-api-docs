+++
title = "ActionSlotHasLeapKeepTargetFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasLeapKeepTargetFailure

Checks if the specified action slot has a failure condition for keeping the target when using a leap ability.

## Signature

```lua
ActionSlotHasLeapKeepTargetFailure(luaindex actionSlotIndex, HotBarCategory: nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | HotBarCategory: nilable | The category of the hotbar (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has a leap keep target failure, false otherwise. |

## Example

No examples found in call sites.
