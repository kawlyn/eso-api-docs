+++
title = "GetItemEquipmentFilterType"
api_version = "101051"
category = "General"
+++

# GetItemEquipmentFilterType

Returns the equipment filter type for a specific inventory slot.

## Signature

```lua
GetItemEquipmentFilterType(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| equipmentFilterType | [EquipmentFilterType|#EquipmentFilterType] | The equipment filter type for the specified slot. |

## Example

```lua
local equipmentFilterType = GetItemEquipmentFilterType(bagId, slotIndex)
if equipmentFilterType == EQUIPMENT_FILTER_TYPE_NONE then
    return true
end
