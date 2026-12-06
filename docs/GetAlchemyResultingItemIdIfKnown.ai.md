+++
title = "GetAlchemyResultingItemIdIfKnown"
api_version = "101051"
category = "General"
+++

# GetAlchemyResultingItemIdIfKnown

Returns the resulting item ID if the combination of solvent and reagents is known, or nil.

## Signature

```lua
GetAlchemyResultingItemIdIfKnown(*[Bag|#Bag]* _solventBagId_, *integer* _solventSlotIndex_, *[Bag|#Bag]* _reagent1BagId_, *integer* _reagent1SlotIndex_, *[Bag|#Bag]* _reagent2BagId_, *integer* _reagent2SlotIndex_, *[Bag|#Bag]:nilable* _reagent3BagId_, *integer:nilable* _reagent3SlotIndex_, *integer:nilable* _desiredEncodedTraits_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | The bag containing the solvent item. |
| solventSlotIndex | integer | The slot index of the solvent item. |
| reagent1BagId | [Bag|#Bag] | The bag containing the first reagent item. |
| reagent1SlotIndex | integer | The slot index of the first reagent item. |
| reagent2BagId | [Bag|#Bag] | The bag containing the second reagent item. |
| reagent2SlotIndex | integer | The slot index of the second reagent item. |
| reagent3BagId | [Bag|#Bag]:nilable | The bag containing the optional third reagent item. |
| reagent3SlotIndex | integer:nilable | The slot index of the optional third reagent item. |
| desiredEncodedTraits | integer:nilable | The optional encoded traits to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| resultingItemId | integer:nilable | The resulting item ID if known, or nil. |

## Example

```lua
local result = GetAlchemyResultingItemIdIfKnown(self.questItems.solvent.bagId, self.questItems.solvent.slotIndex, reagent1.bagId, reagent1.slotIndex, reagent2.bagId, reagent2.slotIndex)
