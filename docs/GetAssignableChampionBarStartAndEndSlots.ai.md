+++
title = "GetAssignableChampionBarStartAndEndSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetAssignableChampionBarStartAndEndSlots

Returns the starting and ending indices of the action slots that can be assigned on the Champion bar.

## Signature

```lua
GetAssignableChampionBarStartAndEndSlots()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| startActionSlotIndex | luaindex | The starting index of the assignable slots on the Champion bar. |
| endActionSlotIndex | luaindex | The ending index of the assignable slots on the Champion bar. |

## Example

```lua
local startSlotIndex, endSlotIndex = GetAssignableChampionBarStartAndEndSlots()
for actionSlotIndex = startSlotIndex, endSlotIndex do
    local slotControl = CreateControlFromVirtual("$(parent)Slot", self.control, "ZO_ArmoryChampionActionSlot", actionSlotIndex)
end
