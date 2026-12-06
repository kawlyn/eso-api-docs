+++
title = "GetEnchantingResultingItemLink"
api_version = "101051"
category = "General"
+++

# GetEnchantingResultingItemLink

Returns the item link of the enchanted item created from the specified runes.

## Signature

```lua
GetEnchantingResultingItemLink(*[Bag|#Bag]* _potencyRuneBagId_, *integer* _potencyRuneSlotIndex_, *[Bag|#Bag]* _essenceRuneBagId_, *integer* _essenceRuneSlotIndex_, *[Bag|#Bag]* _aspectRuneBagId_, *integer* _aspectRuneSlotIndex_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| potencyRuneBagId | [Bag|#Bag] | Bag ID containing the potency rune. |
| potencyRuneSlotIndex | integer | Slot index of the potency rune. |
| essenceRuneBagId | [Bag|#Bag] | Bag ID containing the essence rune. |
| essenceRuneSlotIndex | integer | Slot index of the essence rune. |
| aspectRuneBagId | [Bag|#Bag] | Bag ID containing the aspect rune. |
| aspectRuneSlotIndex | integer | Slot index of the aspect rune. |
| linkStyle | [LinkStyle|#LinkStyle] | The style to use for the item link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string of the resulting enchanted item. |

## Example

```lua
local itemLink = GetEnchantingResultingItemLink(INVENTORY_BACKPACK, 1, INVENTORY_BACKPACK, 2, INVENTORY_BACKPACK, 3, LINK_STYLE_SHORT)
