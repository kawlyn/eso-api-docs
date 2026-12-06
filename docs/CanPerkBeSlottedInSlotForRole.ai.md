+++
title = "CanPerkBeSlottedInSlotForRole"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# CanPerkBeSlottedInSlotForRole

Checks if a specific vengeance perk can be slotted into a specific slot for a specific role.

## Signature

```lua
CanPerkBeSlottedInSlotForRole(luaindex slotIndex, [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] aSlotFlag, luaindex:nilable roleIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| slotIndex | luaindex | The index of the slot. |
| aSlotFlag | [VengeancePerkSlotFlags|#VengeancePerkSlotFlags] | The slot flag. |
| roleIndex | luaindex:nilable | The index of the role. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [VengeanceActionResult|#VengeanceActionResult] | The result of the check. |

## Example

```lua
local slotIndex = 1
local aSlotFlag = VENGEANCE_PERK_SLOT_FLAG_1
local roleIndex = 1

local canEquipResult = CanPerkBeSlottedInSlotForRole(slotIndex, aSlotFlag, roleIndex)
if canEquipResult == VENGEANCE_ACTION_RESULT_SUCCESS then
    -- Perk can be slotted
end
