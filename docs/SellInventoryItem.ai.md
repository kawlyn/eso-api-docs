+++
title = "SellInventoryItem"
api_version = "101051"
category = "General"
+++

# SellInventoryItem

Sells a specified quantity of an item from a specific bag and slot.

## Signature

```lua
SellInventoryItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *integer* _quantity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The ID of the bag containing the item. |
| slotIndex | integer | The index of the item slot within the bag. |
| quantity | integer | The number of items to sell. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SellInventoryItem(bag, slot, stackCount)
