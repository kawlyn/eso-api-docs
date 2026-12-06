+++
title = "GetEnchantedItemResultingItemLink"
api_version = "101051"
category = "General"
+++

# GetEnchantedItemResultingItemLink

Returns the item link of the resulting item after applying an enchantment.

## Signature

```lua
GetEnchantedItemResultingItemLink([Bag|#Bag] itemBagId, integer itemSlotIndex, [Bag|#Bag] enchantmentBagId, integer enchantmentSlotIndex, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemBagId | [Bag|#Bag] | None |
| itemSlotIndex | integer | None |
| enchantmentBagId | [Bag|#Bag] | None |
| enchantmentSlotIndex | integer | None |
| linkStyle | [LinkStyle|#LinkStyle] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | None |

## Example

```lua
local itemLink = GetEnchantedItemResultingItemLink(itemBagId, itemIndex, enchantmentBagId, enchantmentIndex)
