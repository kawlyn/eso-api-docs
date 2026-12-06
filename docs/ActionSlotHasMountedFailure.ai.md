+++
title = "ActionSlotHasMountedFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasMountedFailure

Checks whether the specified action slot has a mounted failure condition.

## Signature

```lua
ActionSlotHasMountedFailure(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has a mounted failure, false otherwise. |

## Example

No examples found in call sites.
