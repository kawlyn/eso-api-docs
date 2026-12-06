+++
title = "CanConvertItemStyle"
api_version = "101051"
category = "General"
+++

# CanConvertItemStyle

Determines whether an item in a specific slot can be converted to a specified style.

## Signature

```lua
CanConvertItemStyle([Bag|#Bag] itemToBagId, integer itemToSlotIndex, integer newStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToBagId | [Bag|#Bag] | The bag ID containing the item to convert. |
| itemToSlotIndex | integer | The index of the item slot within the specified bag. |
| newStyle | integer | The style ID to which the item can be converted. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canConvert | bool | `true` if the item can be converted, otherwise `false`. |

## Example

```lua
local function CanConvertToStyle(inventorySlot, toStyle)
    local bag, index = ZO_Inventory_GetBagAndIndex(inventorySlot)
    if CanUseSecondaryActionOnSlot(inventorySlot) and not IsItemPlayerLocked(bag, index) then
        return CanConvertItemStyle(bag, index, toStyle)
    end
end
