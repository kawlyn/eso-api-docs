+++
title = "ActionSlotHasActivationHighlight"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ActionSlotHasActivationHighlight

Checks if the specified action slot has an activation highlight.

## Signature

```lua
ActionSlotHasActivationHighlight(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| status | bool | True if the slot has an activation highlight, otherwise false. |

## Example

```lua
local slotNum = 1
local hotbarCategory = HOTBAR_CATEGORY_MAIN
local hasHighlight = ActionSlotHasActivationHighlight(slotNum, hotbarCategory)
