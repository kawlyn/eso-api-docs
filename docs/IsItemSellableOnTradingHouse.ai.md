+++
title = "IsItemSellableOnTradingHouse"
api_version = "101051"
category = "General"
+++

# IsItemSellableOnTradingHouse

Checks if an item in a specific bag and slot can be sold on the Trading House.

## Signature

```lua
IsItemSellableOnTradingHouse(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeSold | bool | True if the item can be sold, false otherwise. |

## Example

```lua
local function IsItemSellable(slot)
    return IsItemSellableOnTradingHouse(slot.bagId, slot.slotIndex)
end
