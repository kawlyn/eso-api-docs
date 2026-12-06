+++
title = "ActionSlotHasCostFailure"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasCostFailure

Checks if the specified action slot has a cost-related failure, such as insufficient resources or soul gems.

## Signature

```lua
ActionSlotHasCostFailure(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has a cost failure, false otherwise. |

## Example

```lua
local costFailure = ActionSlotHasCostFailure(slotNum, hotbarCategory)
