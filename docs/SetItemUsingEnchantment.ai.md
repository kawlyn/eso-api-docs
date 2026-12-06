+++
title = "SetItemUsingEnchantment"
api_version = "101051"
category = "General"
+++

# SetItemUsingEnchantment

Sets the item tooltip to display the specified enchantment.

## Signature

```lua
SetItemUsingEnchantment(*[Bag|#Bag]* _itemBagIndex_, *integer* _itemSlotIndex_, *[Bag|#Bag]* _enchantmentBagIndex_, *integer* _enchantmentSlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemBagIndex | [Bag|#Bag] | The bag index of the item. |
| itemSlotIndex | integer | The slot index of the item. |
| enchantmentBagIndex | [Bag|#Bag] | The bag index of the enchantment. |
| enchantmentSlotIndex | integer | The slot index of the enchantment. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetItemUsingEnchantment(bag, index, inventorySlot.enchantmentBagId, inventorySlot.enchantmentSlotIndex)
