+++
title = "GetItemEquippedComparisonEquipSlots"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetItemEquippedComparisonEquipSlots

Returns the equipment slots where the item in the specified bag slot is currently equipped or compared.

## Signature

```lua
*GetItemEquippedComparisonEquipSlots(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipSlot1 | [EquipSlot|#EquipSlot] | The first equipped slot. |
| equipSlot2 | [EquipSlot|#EquipSlot] | The second equipped slot. |

## Example

```lua
local equipSlot1, equipSlot2 = GetItemEquippedComparisonEquipSlots(bagId, slotIndex)
