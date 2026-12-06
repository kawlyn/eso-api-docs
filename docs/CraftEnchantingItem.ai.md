+++
title = "CraftEnchantingItem"
api_version = "101051"
category = "General"
+++

# CraftEnchantingItem

Crafts an item using specified enchanting runes and a number of iterations.

## Signature

```lua
CraftEnchantingItem([Bag|#Bag] potencyRuneBagId, integer potencyRuneSlotIndex, [Bag|#Bag] essenceRuneBagId, integer essenceRuneSlotIndex, [Bag|#Bag] aspectRuneBagId, integer aspectRuneSlotIndex, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| potencyRuneBagId | [Bag|#Bag] | The bag ID containing the potency rune. |
| potencyRuneSlotIndex | integer | The slot index of the potency rune. |
| essenceRuneBagId | [Bag|#Bag] | The bag ID containing the essence rune. |
| essenceRuneSlotIndex | integer | The slot index of the essence rune. |
| aspectRuneBagId | [Bag|#Bag] | The bag ID containing the aspect rune. |
| aspectRuneSlotIndex | integer | The slot index of the aspect rune. |
| numIterations | integer | The number of iterations to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CraftEnchantingItem(self:GetAllCraftingParameters(numIterations))
