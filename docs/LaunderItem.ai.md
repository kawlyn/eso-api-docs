+++
title = "LaunderItem"
api_version = "101051"
category = "General"
+++

# LaunderItem

Sells a specified quantity of items from a specific bag and slot.

## Signature

```lua
LaunderItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *integer* _quantity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item to launder. |
| slotIndex | integer | The slot index within the bag. |
| quantity | integer | The number of items to launder. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local bag, index = ZO_Inventory_GetBagAndIndex(inventorySlot)
local stackCount = ZO_InventorySlot_GetStackCount(inventorySlot)
if stackCount > 0 then
    LaunderItem(bag, index, stackCount)
end
