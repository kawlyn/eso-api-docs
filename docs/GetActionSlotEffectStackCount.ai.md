+++
title = "GetActionSlotEffectStackCount"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionSlotEffectStackCount

Returns the number of effect stacks for a specific action slot.

## Signature

```lua
GetActionSlotEffectStackCount(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stackCount | integer | The number of effect stacks. |

## Example

```lua
local stackCount = GetActionSlotEffectStackCount(slotNum, hotbarCategory)
physicalSlot:SetStackCount(stackCount)
