+++
title = "GetAssignableAbilityBarStartAndEndSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetAssignableAbilityBarStartAndEndSlots

Returns the starting and ending indices for assignable ability bar slots.

## Signature

```lua
GetAssignableAbilityBarStartAndEndSlots()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startActionSlotIndex | luaindex | The starting index of the assignable ability bar slots. |
| endActionSlotIndex | luaindex | The ending index of the assignable ability bar slots. |

## Example

```lua
local startSlot, endSlot = GetAssignableAbilityBarStartAndEndSlots()
