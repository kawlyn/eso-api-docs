+++
title = "GetEquippedItemInfo"
api_version = "101051"
category = "General"
+++

# GetEquippedItemInfo

Returns information about the item currently equipped in the specified slot.

## Signature

```lua
GetEquippedItemInfo(*[EquipSlot|#EquipSlot]* _equipSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot | #EquipSlot | The equipped slot to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | string | The icon texture path of the item. |
| slotHasItem | bool | True if the slot contains an item. |
| sellPrice | integer | The sell price of the item. |
| isHeldSlot | bool | True if the slot is a held slot. |
| isHeldNow | bool | True if the slot is currently held. |
| locked | bool | True if the item is locked. |

## Example

No examples found in call sites.
