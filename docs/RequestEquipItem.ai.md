+++
title = "RequestEquipItem"
api_version = "101051"
category = "General"
+++

# RequestEquipItem

Requests the game to equip an item from a specific bag slot to a specific equipment slot.

## Signature

```lua
RequestEquipItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *[Bag|#Bag]* _wornBagId_, *[EquipSlot|#EquipSlot]* _equipSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The index of the item slot. |
| wornBagId | [Bag|#Bag] | The bag ID where the item is currently equipped. |
| equipSlot | [EquipSlot|#EquipSlot] | The equipment slot to equip the item into. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestEquipItem(bagId, slotIndex, BAG_WORN, equipSlot)
