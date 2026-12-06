+++
title = "GetActionSlotEffectTimeRemaining"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionSlotEffectTimeRemaining

Returns the time remaining in milliseconds for the effect on the specified action slot.

## Signature

```lua
GetActionSlotEffectTimeRemaining(*luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingMilliseconds | integer | The time remaining in milliseconds. |

## Example

```lua
local timeRemainingMS = GetActionSlotEffectTimeRemaining(slotNum, g_backHotbar)
