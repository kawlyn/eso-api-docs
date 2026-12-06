+++
title = "IsItemChargeable"
api_version = "101051"
category = "General"
+++

# IsItemChargeable

Checks if the item in the specified slot can be recharged.

## Signature

```lua
IsItemChargeable(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The index of the item slot within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rechargeable | bool | True if the item can be recharged, false otherwise. |

## Example

```lua
local bagId = BAG_BACKPACK
local slotIndex = 1
if IsItemChargeable(bagId, slotIndex) then
    print("Item can be charged.")
end
