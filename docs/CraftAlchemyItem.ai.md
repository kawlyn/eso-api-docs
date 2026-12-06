+++
title = "CraftAlchemyItem"
api_version = "101051"
category = "General"
+++

# CraftAlchemyItem

Creates an alchemy item using the specified solvent and reagents for the given number of iterations.

## Signature

```lua
CraftAlchemyItem([Bag|#Bag] solventBagId, integer solventSlotIndex, [Bag|#Bag] reagent1BagId, integer reagent1SlotIndex, [Bag|#Bag] reagent2BagId, integer reagent2SlotIndex, [Bag|#Bag]:nilable reagent3BagId, integer:nilable reagent3SlotIndex, integer numIterations)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | The bag ID containing the solvent. |
| solventSlotIndex | integer | The slot index of the solvent. |
| reagent1BagId | [Bag|#Bag] | The bag ID containing the first reagent. |
| reagent1SlotIndex | integer | The slot index of the first reagent. |
| reagent2BagId | [Bag|#Bag] | The bag ID containing the second reagent. |
| reagent2SlotIndex | integer | The slot index of the second reagent. |
| reagent3BagId | [Bag|#Bag]:nilable | The bag ID containing the third reagent, or nil. |
| reagent3SlotIndex | integer:nilable | The slot index of the third reagent, or nil. |
| numIterations | integer | The number of times to perform the crafting process. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CraftAlchemyItem(INVENTORY_BACKPACK, 1, INVENTORY_BACKPACK, 2, INVENTORY_BACKPACK, 3, INVENTORY_BACKPACK, 4, 1)
