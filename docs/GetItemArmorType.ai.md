+++
title = "GetItemArmorType"
api_version = "101051"
category = "General"
+++

# GetItemArmorType

Returns the armor type of the item located at the specified bag and slot index.

## Signature

```lua
GetItemArmorType(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| armorType | [ArmorType|#ArmorType] | The armor type of the item. |

## Example

```lua
local armorType = GetItemArmorType(bagId, slotIndex)
if armorType ~= ARMORTYPE_NONE then
    -- Handle valid armor type
end
