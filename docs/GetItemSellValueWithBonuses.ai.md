+++
title = "GetItemSellValueWithBonuses"
api_version = "101051"
category = "General"
+++

# GetItemSellValueWithBonuses

Calculates the sell price of an item, including applicable bonuses, for a specific bag slot.

## Signature

```lua
*GetItemSellValueWithBonuses(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sellPrice | integer | The calculated sell price. |

## Example

```lua
local calcSellPrice = GetItemSellValueWithBonuses(itemData.bag, itemData.slot)
