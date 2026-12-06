+++
title = "SetPendingAlchemyItem"
api_version = "101051"
category = "General"
+++

# SetPendingAlchemyItem

Sets the pending alchemy item details on a tooltip control for previewing.

## Signature

```lua
SetPendingAlchemyItem(*[Bag|#Bag]* _solventBagId_, *integer* _solventSlotIndex_, *[Bag|#Bag]* _reagent1BagId_, *integer* _reagent1SlotIndex_, *[Bag|#Bag]* _reagent2BagId_, *integer* _reagent2SlotIndex_, *[Bag|#Bag]:nilable* _reagent3BagId_, *integer:nilable* _reagent3SlotIndex_)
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
| None | None | None |

## Example

```lua
self.tooltip:SetPendingAlchemyItem(self:GetAllCraftingBagAndSlots())
