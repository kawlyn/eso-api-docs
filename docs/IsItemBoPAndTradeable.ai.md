+++
title = "IsItemBoPAndTradeable"
api_version = "101051"
category = "General"
+++

# IsItemBoPAndTradeable

Checks if an item is both Bound on Pickup and Tradeable.

## Signature

```lua
IsItemBoPAndTradeable(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | Bag | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBoPAndTradeable | bool | True if the item is both Bound on Pickup and Tradeable, otherwise false. |

## Example

```lua
local bagId = INVENTORY_BACKPACK
local slotIndex = 1
if IsItemBoPAndTradeable(bagId, slotIndex) then
    print("Item is Bound on Pickup and Tradeable")
else
    print("Item is not both BoP and Tradeable")
end
