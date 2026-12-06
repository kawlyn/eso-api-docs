+++
title = "ActionSlotHasReincarnatingFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasReincarnatingFailure

Checks if the specified action slot has a reincarnating failure condition.

## Signature

```lua
ActionSlotHasReincarnatingFailure(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has a reincarnating failure, false otherwise. |

## Example

No examples found in call sites.
