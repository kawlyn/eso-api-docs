+++
title = "GetWornItemInfo"
api_version = "101051"
category = "General"
+++

# GetWornItemInfo

Returns information about the item currently equipped in the specified slot, including whether an item exists, its icon, and lock status.

## Signature

```lua
GetWornItemInfo([Bag] wornBagId, [EquipSlot] equipSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| wornBagId | Bag | The ID of the worn bag to check. |
| equipSlot | EquipSlot | The equip slot index to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slotHasItem | bool | True if an item is currently equipped in the slot. |
| icon | textureName | The texture name of the item. |
| isHeldSlot | bool | True if the slot is a held slot. |
| isHeldNow | bool | True if the item is currently held. |
| isLocked | bool | True if the item is locked. |

## Example

```lua
local slotHasItem, iconFile, _, _, locked = GetWornItemInfo(BAG_WORN, EQUIP_SLOT_MAIN_HAND)
if slotHasItem then
    print("Equipped item icon:", iconFile)
end
