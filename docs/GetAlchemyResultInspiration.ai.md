+++
title = "GetAlchemyResultInspiration"
api_version = "101051"
category = "General"
+++

# GetAlchemyResultInspiration

Calculates the inspiration value gained from alchemy based on the specified solvent and reagent slots.

## Signature

```lua
GetAlchemyResultInspiration(*[Bag|#Bag]* _solventBagId_, *integer* _solventSlotIndex_, *[Bag|#Bag]* _reagent1BagId_, *integer* _reagent1SlotIndex_, *[Bag|#Bag]* _reagent2BagId_, *integer* _reagent2SlotIndex_, *[Bag|#Bag]:nilable* _reagent3BagId_, *integer:nilable* _reagent3SlotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | Bag ID containing the solvent. |
| solventSlotIndex | integer | Slot index of the solvent. |
| reagent1BagId | [Bag|#Bag] | Bag ID containing the first reagent. |
| reagent1SlotIndex | integer | Slot index of the first reagent. |
| reagent2BagId | [Bag|#Bag] | Bag ID containing the second reagent. |
| reagent2SlotIndex | integer | Slot index of the second reagent. |
| reagent3BagId | [Bag|#Bag]:nilable | Bag ID containing the third reagent (optional). |
| reagent3SlotIndex | integer:nilable | Slot index of the third reagent (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inspiration | integer | The inspiration value gained from the alchemy craft. |

## Example

No examples found in call sites.
