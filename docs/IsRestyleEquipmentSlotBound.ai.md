+++
title = "IsRestyleEquipmentSlotBound"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsRestyleEquipmentSlotBound

Checks whether a specific equipment slot is bound for restyling.

## Signature

```lua
IsRestyleEquipmentSlotBound(*[EquipSlot|#EquipSlot]* _equipSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot | [EquipSlot|#EquipSlot] | The equipment slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBound | bool | True if the slot is bound, otherwise false. |

## Example

```lua
local isBound = IsRestyleEquipmentSlotBound(EQUIP_SLOT_BODY)
