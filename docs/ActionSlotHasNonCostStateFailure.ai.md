+++
title = "ActionSlotHasNonCostStateFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasNonCostStateFailure

Checks if an action slot has a failure state related to non-cost issues, such as item quantity or soul gem availability.

## Signature

```lua
ActionSlotHasNonCostStateFailure(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has a non-cost state failure; otherwise, false. |

## Example

```lua
local nonCostFailure = ActionSlotHasNonCostStateFailure(slotNum, hotbarCategory)
self.useFailure = costFailure or nonCostFailure
