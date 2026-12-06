+++
title = "IsLockedWeaponSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsLockedWeaponSlot

Checks if the specified equipment slot is locked.

## Signature

```lua
IsLockedWeaponSlot(*[EquipSlot|#EquipSlot]* _equipSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot | [EquipSlot|#EquipSlot] | The equipment slot to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| locked | bool | `true` if the slot is locked, `false` otherwise. |

## Example

```lua
local equipSlot = EQUIP_SLOT_MAIN_HAND
local locked = IsLockedWeaponSlot(equipSlot)
if not locked then
    print("Slot is unlocked")
end
