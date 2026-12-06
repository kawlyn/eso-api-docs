+++
title = "CanItemTakeEnchantment"
api_version = "101051"
category = "General"
+++

# CanItemTakeEnchantment

Checks if an item in a specific slot can accept an enchantment from another slot.

## Signature

```lua
CanItemTakeEnchantment(*[Bag|#Bag]* _itemToEnchantBagId_, *integer* _itemToEnchantSlotIndex_, *[Bag|#Bag]* _enchantmentToUseBagId_, *integer* _enchantmentToUseSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToEnchantBagId | [Bag|#Bag] | The bag ID containing the item to be enchanted. |
| itemToEnchantSlotIndex | integer | The slot index of the item to be enchanted. |
| enchantmentToUseBagId | [Bag|#Bag] | The bag ID containing the enchantment to use. |
| enchantmentToUseSlotIndex | integer | The slot index of the enchantment to use. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canEnchant | bool | True if the enchantment can be applied to the item, otherwise false. |

## Example

```lua
-- Check if an item in the backpack can accept an enchantment from another slot
local canApply = CanItemTakeEnchantment(INVENTORY_BACKPACK, 1, INVENTORY_BACKPACK, 5)
if canApply then
    print("Enchantment can be applied.")
end
