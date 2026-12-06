+++
title = "GetMaxIterationsPossibleForAlchemyItem"
api_version = "101051"
category = "General"
+++

# GetMaxIterationsPossibleForAlchemyItem

Calculates the maximum number of iterations possible for an alchemy item based on the provided solvent and reagent slots.

## Signature

```lua
GetMaxIterationsPossibleForAlchemyItem(*[Bag|#Bag]* _solventBagId_, *integer* _solventSlotIndex_, *[Bag|#Bag]* _reagent1BagId_, *integer* _reagent1SlotIndex_, *[Bag|#Bag]* _reagent2BagId_, *integer* _reagent2SlotIndex_, *[Bag|#Bag]:nilable* _reagent3BagId_, *integer:nilable* _reagent3SlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | None |
| solventSlotIndex | integer | None |
| reagent1BagId | [Bag|#Bag] | None |
| reagent1SlotIndex | integer | None |
| reagent2BagId | [Bag|#Bag] | None |
| reagent2SlotIndex | integer | None |
| reagent3BagId | [Bag|#Bag]:nilable | None |
| reagent3SlotIndex | integer:nilable | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numIterations | integer | None |
| limitReason | [TradeskillResult|#TradeskillResult] | None |

## Example

```lua
local maxIterations = GetMaxIterationsPossibleForAlchemyItem(self:GetAllCraftingBagAndSlots())
