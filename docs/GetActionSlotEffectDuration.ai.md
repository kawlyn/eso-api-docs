+++
title = "GetActionSlotEffectDuration"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionSlotEffectDuration

Returns the duration of an effect on a specific action slot.

## Signature

```lua
GetActionSlotEffectDuration(luaindex actionSlotIndex, [HotBarCategory|#HotBarCategory]:nilable hotbarCategory)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| durationMilliseconds | integer | The duration of the effect in milliseconds. |

## Example

```lua
local durationMS = GetActionSlotEffectDuration(slotNum, g_backHotbar)
