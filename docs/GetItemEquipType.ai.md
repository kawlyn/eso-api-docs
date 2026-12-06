+++
title = "GetItemEquipType"
api_version = "101051"
category = "General"
+++

# GetItemEquipType

Returns the equip type of the item located in the specified bag and slot index.

## Signature

```lua
GetItemEquipType(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | Bag | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipType | EquipType | The equip type of the item in the specified bag and slot. |

## Example

```lua
local equipType = GetItemEquipType(slot.bagId, slot.slotIndex)
if equipType == EQUIP_TYPE_RING or equipType == EQUIP_TYPE_NECK then
    -- Handle jewelry logic
end
