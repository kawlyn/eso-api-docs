+++
title = "EnchantItem"
api_version = "101051"
category = "General"
+++

# EnchantItem

Applies an enchantment from a source slot to a target item slot.

## Signature

```lua
EnchantItem(*[Bag|#Bag]* _itemToEnchantBagId_, *integer* _itemToEnchantSlotIndex_, *[Bag|#Bag]* _enchantmentToUseBagId_, *integer* _enchantmentToUseSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemToEnchantBagId | [Bag|#Bag] | The bag ID containing the item to enchant. |
| itemToEnchantSlotIndex | integer | The slot index of the item to enchant. |
| enchantmentToUseBagId | [Bag|#Bag] | The bag ID containing the enchantment to apply. |
| enchantmentToUseSlotIndex | integer | The slot index of the enchantment to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
EnchantItem(INVENTORY_BACKPACK, 1, BANK, 0)
