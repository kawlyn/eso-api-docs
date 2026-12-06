+++
title = "GetItemComparisonEquipSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetItemComparisonEquipSlots

Returns the equip slots for an item located in a specific bag and slot.

## Signature

```lua
*GetItemComparisonEquipSlots(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)*
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot1 | [EquipSlot|#EquipSlot] | The first equip slot for the item. |
| equipSlot2 | [EquipSlot|#EquipSlot] | The second equip slot for the item. |

## Example

```lua
local equipSlot1, equipSlot2 = GetItemComparisonEquipSlots(bagId, slotIndex)
