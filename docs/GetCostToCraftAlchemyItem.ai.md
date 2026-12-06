+++
title = "GetCostToCraftAlchemyItem"
api_version = "101051"
category = "General"
+++

# GetCostToCraftAlchemyItem

Calculates the cost to craft an alchemy item using a solvent.

## Signature

```lua
GetCostToCraftAlchemyItem(*[Bag|#Bag]* _solventBagId_, *integer* _solventSlotIndex_, *integer* _numIterations_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | The bag ID of the solvent. |
| solventSlotIndex | integer | The slot index of the solvent. |
| numIterations | integer | The number of iterations for the craft. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost in gold. |

## Example

```lua
local bag, slot = self.solventSlot:GetBagAndSlot()
local cost = GetCostToCraftAlchemyItem(bag, slot)
