+++
title = "GetArmoryBuildEquipSlotInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetArmoryBuildEquipSlotInfo

Returns the state, bag ID, and slot index for an equip slot in a specific armory build.

## Signature

```lua
GetArmoryBuildEquipSlotInfo(luaindex buildIndex, [EquipSlot|#EquipSlot] equipSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |
| equipSlot | [EquipSlot|#EquipSlot] | The equip slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlotState | [ArmoryBuildEquipSlotState|#ArmoryBuildEquipSlotState] | The state of the equip slot. |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Example

```lua
local slotState, bagId, slotIndex = GetArmoryBuildEquipSlotInfo(buildIndex, EQUIP_SLOT_MAIN_HAND)
