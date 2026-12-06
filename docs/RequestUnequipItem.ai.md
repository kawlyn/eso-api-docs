+++
title = "RequestUnequipItem"
api_version = "101051"
category = "General"
+++

# RequestUnequipItem

Requests the unequipping of an item from a specific bag and equip slot.

## Signature

```lua
RequestUnequipItem(*[Bag|#Bag]* _wornBagId_, *[EquipSlot|#EquipSlot]* _equipSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| wornBagId | Bag | The bag ID containing the item to unequip. |
| equipSlot | EquipSlot | The slot where the item is currently equipped. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestUnequipItem(BAG_WORN, EQUIP_SLOT_MAIN_HAND)
