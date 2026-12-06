+++
title = "IsItemEnchantable"
api_version = "101051"
category = "General"
+++

# IsItemEnchantable

Determines if an item in a specific slot is enchantable.

## Signature

```lua
IsItemEnchantable(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | Bag | Bag identifier. |
| slotIndex | integer | Slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enchantable | bool | True if the item is enchantable, false otherwise. |

## Example

```lua
local bag, index = ZO_Inventory_GetBagAndIndex(inventorySlot)
local isEnchantable = IsItemEnchantable(bag, index)
