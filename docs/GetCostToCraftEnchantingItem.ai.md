+++
title = "GetCostToCraftEnchantingItem"
api_version = "101051"
category = "General"
+++

# GetCostToCraftEnchantingItem

Calculates the cost required to craft an enchanting item based on the specified rune bags, slot indices, and number of iterations.

## Signature

```lua
GetCostToCraftEnchantingItem([Bag|#Bag] potencyRuneBagId, integer potencyRuneSlotIndex, [Bag|#Bag] essenceRuneBagId, integer essenceRuneSlotIndex, [Bag|#Bag] aspectRuneBagId, integer aspectRuneSlotIndex, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| potencyRuneBagId | [Bag|#Bag] | The bag ID containing the potency rune. |
| potencyRuneSlotIndex | integer | The slot index of the potency rune within the bag. |
| essenceRuneBagId | [Bag|#Bag] | The bag ID containing the essence rune. |
| essenceRuneSlotIndex | integer | The slot index of the essence rune within the bag. |
| aspectRuneBagId | [Bag|#Bag] | The bag ID containing the aspect rune. |
| aspectRuneSlotIndex | integer | The slot index of the aspect rune within the bag. |
| numIterations | integer | The number of times to iterate the crafting process. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The total cost required to craft the enchanting item. |

## Example

```lua
local cost = GetCostToCraftEnchantingItem(INVENTORY_BACKPACK, 1, INVENTORY_BACKPACK, 2, INVENTORY_BACKPACK, 3, 1)
