+++
title = "IsEquipable"
api_version = "101051"
category = "General"
+++

# IsEquipable

Checks if an item in a specific slot can be equipped.

## Signature

```lua
IsEquipable(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag identifier. |
| slotIndex | integer | Slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEquipable | bool | Boolean indicating if the item is equipable. |
| resultErrorCodeIfFailed | integer | Error code if the check fails. |

## Example

```lua
local bag = BAG_BACKPACK
local index = 1
local equipSucceeds, possibleError = IsEquipable(bag, index)
if equipSucceeds then
    print("Item is equipable")
end
